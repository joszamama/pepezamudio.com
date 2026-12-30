"""Generate one localized copy of the complete CV for each website language."""
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from shutil import copyfile
from subprocess import check_output
from tempfile import TemporaryDirectory
from pypdf import PdfReader

from checks import fixed_template, check_text
from layout import CV, PUBLIC, ROOT, fonts
from full import overview, papers, software, teaching, outreach, security

# Publications and preprints occupy two pages.
SECTIONS = [overview, papers, software, security, teaching, outreach]

def build():
    data=json.loads(check_output(['node','scripts/cv/data.mjs'],cwd=ROOT))
    os.environ['SOURCE_DATE_EPOCH']=str(int(datetime(2026,12,30,tzinfo=timezone.utc).timestamp()))
    fixed_template(ROOT)
    fonts()
    counts={}
    with TemporaryDirectory() as tmp:
        folder=Path(tmp)
        for lang in ('en','es'):
            cv=CV(lang,len(SECTIONS)+1,folder)
            for section in SECTIONS:
                section(cv,data)
            cv.save()
            pdf=PdfReader(cv.out)
            check_text(lang,[p.extract_text() for p in pdf.pages],data)
            counts[lang]=len(pdf.pages)
            assert counts[lang]==len(pdf.outline)==7
        for pdf in folder.glob('*.pdf'):
            copyfile(pdf,PUBLIC/pdf.name)
        (ROOT/'src/lib/cv-pages.json').write_text(json.dumps(counts,indent=2)+'\n')

if __name__=='__main__':
    build()
