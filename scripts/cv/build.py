"""Build the three localized CVs. Run from the site root with Python and Node."""
import json
import subprocess
from pathlib import Path
from tempfile import TemporaryDirectory
from shutil import copyfile
from pypdf import PdfReader

from layout import CV, NAME, PUBLIC, ROOT, fonts
from profiles import research, research_more, engineering, engineering_more
from full import overview, papers, software, teaching, outreach, security

EDITIONS = {
    'Full-CV': [overview, papers, software, security, teaching, outreach],
    'Research': [research, research_more],
    'Engineering': [engineering, engineering_more],
}


def build():
    data = json.loads(subprocess.check_output(['node', 'scripts/cv/data.mjs'], cwd=ROOT))
    if (data['downloads']['count'] != 231681 or data['counts']['advisories'] != 9
            or {p.get('id') for p in data['publications'] if p.get('accepted')} != {'tablao', 'fancert'}
            or not any(p.get('scheduled') and p.get('id') == 'icse-tutorial' for p in data['publications'])):
        raise ValueError('Check the dated website record against the CV text before updating')
    fonts()
    counts = {}
    with TemporaryDirectory() as tmp:
        folder = Path(tmp)
        for lang in ['en', 'es']:
            counts[lang] = {}
            for kind, sections in EDITIONS.items():
                # Bibliography spans two pages. Only the two short editions have a hard limit.
                cv = CV(kind, lang, len(sections) + int(papers in sections), folder)
                for section in sections:
                    section(cv, data)
                cv.save()
                pdf = PdfReader(cv.out)
                pages = len(pdf.pages)
                if kind != 'Full-CV' and pages > 2:
                    raise ValueError('Short edition exceeds two pages')
                for page in pdf.pages:
                    text = page.extract_text()
                    if NAME not in text or any(mark in text for mark in ['—', '\ufffd', '\x00']):
                        raise ValueError('Invalid text on '+cv.out.name)
                counts[lang][kind] = pages
        for pdf in folder.glob('*.pdf'):
            copyfile(pdf, PUBLIC / pdf.name)
        # Existing inbound links stay usable without maintaining further editions.
        for kind,name in [('Full-CV','cv-december-2026'),('Research','cv-december-2026-one-page')]:
            copyfile(folder/f'Pepe-Zamudio-{kind}-EN.pdf', PUBLIC/(name+'.pdf'))
        (ROOT/'src/lib/cv-pages.json').write_text(json.dumps(counts,indent=2)+'\n')


if __name__ == '__main__':
    build()
