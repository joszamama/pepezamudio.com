"""One-off link previews. Run with Python Playwright and Chromium after changing a story's share line."""
import json
import os
from pathlib import Path
from urllib.parse import urlencode
from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[2]
template = Path(__file__).with_name('card.html').resolve().as_uri()

def render(page, lang, name, fields):
    target = root/'public'/'media'/'share'/lang
    target.mkdir(parents=True, exist_ok=True)
    page.goto(template+'?'+urlencode({'lang':lang, **fields}))
    page.evaluate('document.fonts.ready')
    page.wait_for_function('Array.from(document.images).every(i=>i.naturalWidth>0)')
    page.evaluate("""() => {
      const title=document.querySelector('h1');
      let size=parseFloat(getComputedStyle(title).fontSize);
      while(document.querySelector('main>div').offsetHeight>510 && size>50)
        title.style.fontSize=--size+'px';
    }""")
    assert page.evaluate('document.querySelector("main>div").offsetHeight<=510 && document.documentElement.scrollWidth===1200'), name
    page.screenshot(path=str(target/(name+'.png')))

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH'), headless=True)
    page = browser.new_page(viewport={'width':1200,'height':630})
    for lang in ['en','es']:
        content = root/'src'/'content'/('stories-es' if lang=='es' else 'stories')
        for story in sorted(content.glob('*.md')):
            fields = {}
            for line in story.read_text(encoding='utf-8').split('---',2)[1].splitlines():
                key, _, value = line.partition(': ')
                if key in ['story','share','project']:
                    fields[key] = json.loads(value)
            if 'share' in fields:
                render(page,lang,story.stem,fields)
    render(page,'es','profile',{'profile':'yes'})
    browser.close()
