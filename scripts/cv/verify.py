"""Cross-check rendered PDFs, the visible navigation, the website archive and citations."""
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import urlsplit
from pypdf import PdfReader

root = Path(__file__).resolve().parents[2]
dist = root/'dist'
pdf_dir = dist if dist.is_dir() else root/'public'
counts = json.loads((root/'src/lib/cv-pages.json').read_text())
data = json.loads(subprocess.check_output(['node','scripts/cv/data.mjs'],cwd=root))
documents = list(pdf_dir.glob('Pepe-Zamudio-*.pdf'))
assert len(documents) == 6


def words(s):
    return ''.join(ch for ch in s.casefold() if ch.isalnum())


for path in sorted(documents):
    doc = PdfReader(path)
    lang = path.stem[-2:].lower()
    kind = path.stem.removeprefix('Pepe-Zamudio-')[:-3]
    assert len(doc.pages) == len(doc.outline) == counts[lang][kind]
    assert doc.trailer['/Root']['/Lang'] == lang
    assert kind == 'Full-CV' or len(doc.pages) <= 2
    assert path.read_bytes() == (root/'public'/path.name).read_bytes()
    pages = [page.extract_text() for page in doc.pages]
    body = ' '.join(pages)
    assert '—' not in body and '@cispa' not in body and '\ufffd' not in body
    for s in ['José Antonio Zamudio Amaya','Google PhD Fellow','jose.zamudio [at] cispa.de',
              'Fandango','Compás','Tablao','TensorFlow','DoGFuzz','122','72','53','32','21']:
        assert s in body, (path,s)
    if kind == 'Engineering':
        for s in ['CISPA','Python','OpenCV','FlamaPy','parse5','CVE','2027']:
            assert s in pages[0], s
    if kind == 'Research':
        assert all(w in pages[0] for w in ['ISSTA 2025','ASE 2026','ICST 2027','GnuTLS'])
    urls = set()
    for page in doc.pages:
        for obj in page.get('/Annots',[]):
            annot = obj.get_object()
            url = annot['/A']['/URI']
            urls.add(url)
            parts = urlsplit(url)
            assert parts.scheme == 'https' and parts.netloc, url
            x0,y0,x1,y1 = map(float,annot['/Rect'])
            assert 0 <= x0 < x1 <= float(page.mediabox.width)
            assert 0 <= y0 < y1 <= float(page.mediabox.height)
            if parts.hostname != 'pepezamudio.com':
                continue
            assert parts.path.startswith('/es/') == (lang == 'es') or parts.path.startswith('/slides/'), url
            if dist.is_dir():
                html = (dist/parts.path.lstrip('/')/'index.html').read_text()
                if parts.fragment:
                    assert f'id="{parts.fragment}"' in html, url
    if kind == 'Full-CV':
        for row in [*data['publications'],*data['notices'],*[i for g in data['pressGroups'] for i in g['items']]]:
            assert row['url'] in urls, row['url']
        for row in data['publications'] + data['talks']:
            name = row.get('titleEs',row['title']) if lang=='es' else row['title']
            assert words(name) in words(body),name
        for row in data['notices']:
            assert row['id'] in body,row['id']
    print(path.name, len(pages),'pages,',len(urls),'unique links')

if dist.is_dir():
    for path in dist.rglob('*.html'):
        html = path.read_text()
        if 'class="site-header ' not in html:
            continue
        lang = 'es' if path.relative_to(dist).parts[0]=='es' else 'en'
        records = re.findall(r'href="/Pepe-Zamudio-(Full-CV|Research|Engineering)-(EN|ES)\.pdf"[^>]*aria-label="([^"]+)"',html)
        expected = ['Full-CV','Research','Engineering']
        assert [r[0] for r in records] == expected*(2 if path.parent.name=='about' else 1),path
        for variant,code,label in records:
            assert lang == code.lower() and '('+str(counts[lang][variant])+' ' in label,path
