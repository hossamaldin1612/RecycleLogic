from playwright.sync_api import sync_playwright
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);page=b.new_page(viewport={'width':390,'height':844},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.set_content((root/'index.html').read_text());assert page.locator('#sortview').is_visible();assert page.locator('.empty').first.is_visible()
 page.locator('[data-item=water]').click();assert page.locator('.group.green .row').count()==1;assert page.locator('.tip').count()==1
 page.locator('[data-item=bag]').click();page.locator('[data-item=yogurt]').click();assert page.locator('.group.black .row').count()==1;assert page.locator('.group.unknown .row').count()==1
 page.locator('[data-try]').click();assert page.locator('#ruleview').is_visible();assert page.locator('.audit-head.bad').is_visible();assert page.locator('.exceptions .audititem').count()==4;assert page.locator('.unresolved .audititem').count()==3
 page.locator('[data-quick=plastic]').click();page.locator('[data-narrow]').click();assert page.locator('.exceptions').count()==0;assert page.locator('#extra').input_value()=='pet'
 page.locator('[data-quick=dry]').click();assert page.locator('.exceptions .audititem').count()==2
 page.locator('#predicate').select_option('glass');page.locator('#auditbtn').click();assert 'Broken glass' in page.locator('.exceptions').inner_text()
 page.locator('#target').select_option('black');page.locator('#auditbtn').click();assert page.locator('.exceptions .audititem').count()==2
 page.locator('#lang').click();assert page.locator('html').get_attribute('dir')=='rtl';assert page.evaluate('document.documentElement.scrollWidth <= innerWidth');assert page.locator('.exceptions').is_visible()
 page.locator('#researchtitle').click()
 with page.expect_download() as d:page.locator('#export').click()
 payload=json.loads(Path(d.value.path()).read_text());assert payload['version']==6 and payload['rule']['target']=='black';assert len(payload['audit']['exceptions'])==2
 page.locator('#sorttab').click();assert page.locator('.group.green .row').count()==1;page.locator('[data-remove=bag]').click();assert page.locator('.group.black').count()==0;page.locator('#clear').click();assert page.locator('#results .empty').count()==1
 page.locator('#search').fill('battery');page.locator('[data-item=battery]').click();assert page.locator('.group.confirm').count()==1
 assert not errors,errors
 page.locator('#clear').click();page.locator('#search').fill('');page.locator('#lang').click();page.locator('#researchtitle').click();page.set_viewport_size({'width':1280,'height':900})
 for item in ['water','bag','box']:page.locator('[data-item='+item+']').click()
 page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(root/'tests'/'sort-preview.png'),full_page=True)
 page.locator('[data-try]').click();page.locator('[data-quick=plastic]').click();page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(root/'tests'/'rule-preview.png'),full_page=True)
 page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'tests'/'mobile-preview.png'),full_page=True)
 assert not errors,errors;b.close()
 print('PASS: inline HTML render (local file navigation blocked by environment policy), selection, routes, unknown, automatic contrast, linked rule audit, narrower rule, dry/glass/target changes, RTL, export, persisted selection, remove, clear, search, mobile overflow, no JavaScript errors')
