"""Cross-check rendered PDFs, the visible navigation, the website archive and citations."""
import json
import re
import subprocess
from pathlib import Path
from urllib.parse import urlsplit
from pypdf import PdfReader
from checks import fixed_template, check_text, words

root = Path(__file__).resolve().parents[2]
fixed_template(root)
dist = root/'dist'
pdf_dir = dist if dist.is_dir() else root/'public'
counts = json.loads((root/'src/lib/cv-pages.json').read_text())
data = json.loads(subprocess.check_output(['node','scripts/cv/data.mjs'],cwd=root))
expected = {f'Pepe-Zamudio-Full-CV-{lang}.pdf' for lang in ('EN','ES')}
for folder in (pdf_dir, root/'public'):
    assert {p.name for p in folder.glob('*.pdf')}==expected,folder
documents=[pdf_dir/name for name in expected]
for path in sorted(documents):
    doc = PdfReader(path)
    lang = path.stem[-2:].lower()
    assert len(doc.pages)==len(doc.outline)==counts[lang]
    catalog=doc.trailer['/Root']
    assert catalog['/Lang']==lang and catalog['/MarkInfo']['/Marked']
    sections=catalog['/StructTreeRoot']['/K'][0].get_object()['/K']
    assert len(sections)==counts[lang]
    assert path.read_bytes() == (root/'public'/path.name).read_bytes()
    pages = [page.extract_text() for page in doc.pages]
    check_text(lang,pages,data)
    for i,section in enumerate(sections):
        page=doc.pages[i]
        assert page['/Tabs']=='/S' and page['/StructParents']==i
        parts=[p.get_object() for p in section.get_object()['/K']]
        assert any(p['/S']==('/H1' if i==0 else '/H2') for p in parts)
        if i==0:
            headings=[j for j,p in enumerate(parts) if p['/S']=='/H2']
            assert len(headings)==4
            profile=[p['/Alt'] for p in parts[headings[0]:headings[1]] if p['/S']=='/Link']
            assert profile[1:]==(['Software engineering','Security','AI4SE'] if lang=='en' else
                                ['Ingeniería del software','Seguridad','AI4SE']),profile
        if i==3:
            assert sum(p['/S']=='/H3' for p in parts)==2
        ids=[int(n) for n in re.findall(rb'/MCID (\d+)',page.get_contents().get_data())]
        assert ids==list(range(len(parts)))
        assert [node['/K'][0] for node in parts]==ids
        text=pages[i]
        assert (f'Page {i+1} of 7' if lang=='en' else f'Página {i+1} de 7') in text
    for page in doc.pages:
        # ReportLab's SVG renderer sets a font while drawing the PZ paths.
        # Check actual text runs instead of fonts that have no glyphs on the page.
        def verify_run(text, cm, tm, font, size):
            if text.strip():
                assert 'Inter' in font['/BaseFont'],font['/BaseFont']
                assert '/ToUnicode' in font and '/FontFile2' in font['/FontDescriptor']
        page.extract_text(visitor_text=verify_run)
    urls = set()
    for page in doc.pages:
        for obj in page.get('/Annots',[]):
            annot = obj.get_object()
            assert annot['/Contents'] and '/StructParent' in annot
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

    assert {u for u in urls if 'linkedin.com/in/' in u} == {'https://www.linkedin.com/in/pepezamudio/'}
    for row in [*data['publications'],*data['notices'],*[i for g in data['pressGroups'] for i in g['items']]]:
        assert row['url'] in urls, row['url']
    print(path.name, len(pages),'pages,',len(urls),'unique links')

if dist.is_dir():
    checked=0
    for path in dist.rglob('*.html'):
        html = path.read_text()
        assert not re.search(r'/(?:Pepe-Zamudio-(?:Engineering|Research)-[A-Z]+|cv-[^"/]+)\.pdf',html),path
        if 'class="site-header ' not in html:
            continue
        lang = 'es' if path.relative_to(dist).parts[0]=='es' else 'en'
        records = re.findall(r'href="/(Pepe-Zamudio-[^"]+\.pdf)"[^>]*aria-label="([^"]+)"',html)
        assert len(records)==(2 if path.parent.name=='about' else 1),path
        for filename,label in records:
            assert filename==f'Pepe-Zamudio-Full-CV-{lang.upper()}.pdf',path
            assert str(counts[lang])+(' páginas' if lang=='es' else ' pages') in label,path
        checked+=1
    assert checked>=4, 'Check the header selector'
    print('Checked localized navigation on',checked,'pages')
