from playwright.sync_api import sync_playwright
from pathlib import Path
import json
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox']);page=b.new_page(viewport={'width':1280,'height':900},accept_downloads=True);errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.route('https://fonts.googleapis.com/**',lambda r:r.abort());page.set_content((root/'index.html').read_text());assert page.locator('.tab').count()==2;assert page.locator('#tour').is_visible();page.locator('#next-tour').click();assert '2/3' in page.locator('#tour').inner_text();page.locator('#skip-tour').click();assert not page.locator('#tour').is_visible();page.locator('#help').click();assert page.locator('#tour').is_visible();page.locator('#skip-tour').click()
 page.locator('[data-item=water]').click();assert page.locator('.group.green .row').count()==1;assert 'PET' in page.locator('.decision-why').inner_text();page.locator('[data-state=wetpet]').click();assert page.locator('.group.unknown .row').count()==1;assert page.locator('#count').inner_text()=='1 selected';page.locator('#undo').click();assert page.locator('.group.green .row').count()==1
 page.locator('[data-item=can]').click();page.locator('#search').fill('gas camping');page.locator('[data-item=gas-canister]').click();assert page.locator('.safety-banner').is_visible();assert page.locator('.group.confirm').count()==1;assert 'pressure' in page.locator('.tip').inner_text().lower();page.locator('#search').fill('');page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(root/'tests'/'refined-sort.png'),full_page=True)
 page.locator('#clear').click();page.locator('#search').fill('charcoal');page.locator('[data-item=hot-charcoal]').click();assert page.locator('.group.safety').count()==1;page.locator('[data-state=cold-ash]').click();assert page.locator('.group.unknown').count()==1;assert not page.locator('.group.green,.group.black').count()
 page.locator('#ruletab').click();page.locator('[data-quick=pack]').click();assert '12/12' in page.locator('.repair-count').inner_text();assert '2 exceptions excluded' in page.locator('.try-narrow').inner_text();page.screenshot(path=str(root/'tests'/'refined-rule.png'),full_page=True)
 page.locator('#sorttab').click();assert page.locator('#count').inner_text()=='1 selected';page.locator('#clear').click();page.locator('#lang').click();page.locator('#search').fill('بطاريات');assert page.locator('[data-item=battery]').count()==1;page.locator('[data-item=battery]').click();page.locator('#search').fill('قوارير');assert page.locator('[data-item=water]').count()==1;page.locator('[data-item=water]').click();page.locator('#theme').click();assert page.locator('html').get_attribute('dir')=='rtl';assert page.locator('html').get_attribute('data-theme')=='dark'
 for w in [320,390,768,1280]:
  page.set_viewport_size({'width':w,'height':844});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),w
 page.set_viewport_size({'width':390,'height':844});page.screenshot(path=str(root/'tests'/'refined-mobile.png'),full_page=True);page.locator('#jump').click();page.locator('#researchtitle').click()
 with page.expect_download() as d:page.locator('#export').click()
 payload=json.loads(Path(d.value.path()).read_text());assert payload['version']=='12';assert len(payload['selected'])==2
 assert not errors,errors;b.close()
 print('PASS: two tabs; guide/replay; rich decision; reversible conditions; undo; gas safety; charcoal safety; rule repair; selection persists; Arabic aliases; dark RTL; four widths; JSON export; no JavaScript errors. External fonts blocked; no live-point verification.')
