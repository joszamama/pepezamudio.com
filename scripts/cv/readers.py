"""Optional additional checks with independent PDF engines and per-page text comparison."""
from collections import Counter
from pathlib import Path
import re
from subprocess import check_output
import unicodedata
from xml.etree import ElementTree
from pypdf import PdfReader
from pdfminer.high_level import extract_text

root=Path(__file__).resolve().parents[2]

def tokens(s):
    return re.findall(r'[^\W_]+',unicodedata.normalize('NFC',s).casefold())

def check_reader(name,actual,reference,lang):
    assert len(actual)==len(reference)==7, name
    for i,(page,expected) in enumerate(zip(actual,reference,strict=True)):
        a,b=Counter(tokens(page)),Counter(tokens(expected))
        assert a==b,(name,i+1,a-b,b-a)
    assert actual[0].strip().startswith('José Antonio Zamudio Amaya\n'),name
    first=' '.join(actual[0].split())
    contacts=['CISPA','jose.zamudio [at] cispa.de','pepezamudio.com','Google Scholar','ORCID','github.com/joszamama','LinkedIn']
    idx=[first.index(term) for term in contacts]
    assert idx==sorted(idx) and idx[-1]<first.index('Fandango'),name
    en=lang=='EN'
    for title in (['PhD in Computer Science','MSc in Software Engineering','BSc in Software Engineering']
                  if en else ['Doctorado en Informática','Máster en Ingeniería del Software','Grado en Ingeniería del Software']):
        assert title in first,(name,title)
    bylines=' '.join(actual[1].split())
    role='first author' if en else 'primer autor'
    assert bylines.count('J. A. Zamudio Amaya ('+role+')')==3
    assert 'J. A. Zamudio ('+role+')' in bylines
    assert 'J. A. Zamudio Amaya ('+('coauthor' if en else 'coautor')+')' in bylines
    assert all(term in ' '.join(actual) for term in ['C++','Python','Rust','Java','AI4SE','CVE','OSS-Fuzz'])
    print(lang,name,sum(len(tokens(s)) for s in actual),'text tokens, seven matching pages')

def pages(text):
    return [s for s in text.split('\f') if s.strip()]

for lang in ('EN','ES'):
    file=root/'public'/f'Pepe-Zamudio-Full-CV-{lang}.pdf'
    doc=PdfReader(file)
    reference=[page.extract_text() for page in doc.pages]
    for name,result in [('pypdf',reference),
                        ('Poppler',pages(check_output(['pdftotext',file,'-']).decode())),
                        ('MuPDF',pages(check_output(['mutool','draw','-q','-F','txt',file]).decode())),
                        ('pdfminer.six',pages(extract_text(file)))]:
        check_reader(name,result,reference,lang)
    boxes=ElementTree.fromstring(check_output(['pdftotext','-bbox',file,'-']))
    for word in boxes.findall('.//{*}word'):
        x,y,r,b=[float(word.attrib[att]) for att in ['xMin','yMin','xMax','yMax']]
        assert 34<x<r<562 and 17<y<b<826,(lang,word.text,x,y,r,b)
