"""Negative controls. Corrupt extracted copies in memory, never the source PDFs."""
import json
from pathlib import Path
import subprocess
from pypdf import PdfReader
from checks import check_text

root=Path(__file__).resolve().parents[2]
data=json.loads(subprocess.check_output(['node','scripts/cv/data.mjs'],cwd=root))
papers={p.get('id'):p for p in data['publications']}
cases=0
for lang in ('en','es'):
    en=lang=='en'
    doc=PdfReader(root/'public'/f'Pepe-Zamudio-Full-CV-{lang.upper()}.pdf')
    pages=[p.extract_text() for p in doc.pages]
    check_text(lang,pages,data)
    def rejects(label,index,old,new):
        global cases
        if index != 0:
            pages[index]=" ".join(pages[index].split())
        assert old in pages[index],old
        broken=pages.copy()
        broken[index]=broken[index].replace(old,new,1)
        assert broken!=pages
        try:
            check_text(lang,broken,data)
        except AssertionError:
            print(lang,'rejected',label)
            cases+=1
            return
        raise RuntimeError(f'{lang} should have rejected {label}')

    rejects('missing MATCOM title',1,papers['matcom']['title'],'')
    rejects('missing alphabetical credit',1,papers['matcom']['authorship'][lang],'')
    rejects('changed byline order',1,'E. Barrena, S. Bermudo','S. Bermudo, E. Barrena')
    rejects('wrong MATCOM year',1,'MATCOM 2025','MATCOM 2024')
    rejects('lost acceptance status',1,'Accepted' if en else 'Aceptado','')
    rejects('missing appointment',0,'Universidad Pablo de Olavide','')
    rejects('wrong first-author role',1,'first author' if en else 'primer autor','Coauthor')
    rejects('duplicate preprint in profile',0,'Fandango','Fandango and DoGFuzz')
    rejects('wrong arXiv version date',2,'26 Feb 2026' if en else '26 feb 2026','26 Feb 2025')
    rejects('fused name and affiliation',0,'Amaya\n','Amaya')
    rejects('detached degree',0,'BSc in Software Engineering' if en else 'Grado en Ingeniería del Software','Software Engineering')
    rejects('missing design credit',0,'I designed' if en else 'Diseñé','')
    rejects('missing Compás credit',0,'I created' if en else 'Creé','')
    rejects('omitted Tablao from overview',0,'Tablao','')
    rejects('wrong Seville end date',0,'Feb - Oct 2023' if en else 'Feb - oct 2023','2024')
    rejects('wrong teaching dates',5,'Feb 2024' if en else 'feb 2024','2025')
    rejects('missing Fandango comparison',1,'ISLa','')
    rejects('missing doctoral framing',0,'PhD explores' if en else 'mi tesis','')
    rejects('missing generation aim',0,'combination' if en else 'combinaciones','')
    rejects('missing security example',0,'satellite' if en else 'satélite','')
    rejects('missing AI source',0,'API','')
    rejects('removed engineering result',1,'26%' if en else '26 %','')
    rejects('removed security result',1,'14 vulnerabilities' if en else '14 vulnerabilidades','')
    rejects('removed AI4SE result',3,'OSS-Fuzz','')
    rejects('unequal research headings',3,'Fanbase','AI for software testing' if en else 'IA y pruebas de software')
    rejects('missing industry use',0,'Bosch','')
    rejects('missing advisory impact',0,'CVE','')
    rejects('lost link text',0,'LinkedIn','')
    rejects('changed agent role',3,'I coauthored' if en else 'Soy coautor','I developed')
    rejects('changed agent result',3,'83.7' if en else '83,7','89.5')
    rejects('wrong total issue count',0,str(data['counts']['issues']),'222')
    rejects('omitted reporting credit',4,data['notices'][0]['id'],'')
print('Rejected all',cases,'in-memory regressions')
