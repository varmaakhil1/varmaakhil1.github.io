from pathlib import Path
from playwright.sync_api import sync_playwright
import os
with sync_playwright() as pw:
    browser=pw.chromium.launch(channel=os.getenv('TEST_CHANNEL') or None)
    tab=browser.new_page()
    for width in [360,390,768,1440]:
        tab.set_viewport_size(dict(width=width,height=920))
        for path in Path('.').glob('*.html'):
            tab.goto(path.resolve().as_uri())
            tab.evaluate("async()=>{await Promise.all([...document.images].map(i=>{i.loading='eager';return i.decode()}))}")
            assert tab.evaluate('document.documentElement.scrollWidth <= innerWidth'),(path,width)
            tab.add_script_tag(path=os.getenv('AXE_PATH','node_modules/axe-core/axe.min.js'))
            failures=tab.evaluate('''async()=> (await axe.run(document,{runOnly:{type:"tag",values:["wcag2a","wcag2aa","wcag21a","wcag21aa"]}})).violations.map(v=>[v.id,v.nodes[0].target])''')
            assert not failures,(width,path,failures)
    browser.close()
