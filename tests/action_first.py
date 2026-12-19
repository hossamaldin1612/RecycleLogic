from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 page=b.new_page(viewport={'width':1280,'height':900},reduced_motion='reduce');errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
 page.route('**/*',lambda r:r.abort());page.set_content((root/'index.html').read_text());page.locator('#skip-tour').click();page.locator('#more').click()
 rows=page.evaluate('RHData.items.map(x=>({id:x.id,base:x.stateOf||x.id,route:x.practical?.group||RuleEngine.route(x),practical:!!x.practical,contact:!!x.practical||["special","confirm","bulky","unknown"].includes(RuleEngine.route(x)),action:x.practical?.action||null}))')
 assert len(rows)==79
 for lang,theme,width in [('en','light',1280),('en','dark',320),('ar','light',390),('ar','dark',390)]:
  page.set_viewport_size({'width':width,'height':900})
  if page.locator('html').get_attribute('lang')!=lang:page.locator('#lang').click()
  if (page.locator('html').get_attribute('data-theme')=='dark')!=(theme=='dark'):page.locator('#theme').click()
  for row in rows:
   # Trigger existing UI event handlers; exhaustive coverage without pointer scrolling.
   check=page.evaluate('''r=>{document.querySelector('#clear').click();document.querySelector(`[data-item="${r.base}"]`).click();if(r.id!==r.base)document.querySelector(`[data-picker-state="${r.id}"]`).click();const e=document.querySelector('.group .row .name');const a=e.querySelector('.action-first'),w=e.querySelector('.decision-why'),d=e.querySelector('.item-evidence');return {first:e.querySelector('.result-item-title').nextElementSibling===a,action:a.querySelector('.decision-action span').textContent,why:!!w,order:!!(a.compareDocumentPosition(w)&Node.DOCUMENT_POSITION_FOLLOWING),closed:!d.open,source:d.querySelectorAll('a').length,route:!!e.closest('.group').classList.contains(r.route),contact:!!a.querySelector('a[href="tel:800555"]'),width:document.documentElement.scrollWidth<=innerWidth,cardWidth:a.scrollWidth<=a.clientWidth+1,contrast:getComputedStyle(a).color!==getComputedStyle(a).backgroundColor}}''',row)
   assert check['first'] and check['why'] and check['order'] and check['closed'] and check['source']>=1 and check['route'] and check['width'] and check['cardWidth'] and check['contrast'] and check['action'].strip(),(lang,theme,row,check)
   assert check['contact']==row['contact'],row
   if row['practical']:assert check['action']==row['action'][lang],row
  print(f'PASS {lang}/{theme}/{width}px: all 79 scenarios action-first, correct group, sources, contacts and no horizontal overflow.',flush=True)
 # Actual pointer-driven examples and evidence access.
 page.set_viewport_size({'width':1280,'height':900});page.locator('#lang').click();page.locator('#theme').click();page.locator('#clear').click()
 for item in ['water','battery','sofa']:
  page.locator(f'[data-item="{item}"]').click()
 assert page.locator('.group.confirm .action-first a[href="tel:800555"]').is_visible()
 assert page.locator('.group.bulky .action-first a[href="https://www.tamm.abudhabi/"]').is_visible()
 page.locator('[data-state=wetpet]').click();assert page.locator('.group.prepare .action-first').is_visible()
 page.locator('.group.prepare .item-evidence summary').click();assert page.locator('.group.prepare .item-evidence').get_attribute('open') is not None
 page.locator('.group.prepare .item-evidence summary').click()
 page.locator('#resultscroll').evaluate('(e)=>e.scrollTop=0');page.locator('#pickscroll').evaluate('(e)=>e.scrollTop=0');page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(root/'tests'/'action-first-desktop.png'),full_page=True)
 page.locator('#clear').click();page.locator('[data-item=water]').click();page.locator('[data-state=wetpet]').click();page.locator('#lang').click();page.locator('#theme').click();page.set_viewport_size({'width':390,'height':844});page.locator('#resultpanel').scroll_into_view_if_needed();page.locator('#resultpanel').screenshot(path=str(root/'tests'/'action-first-mobile.png'))
 page.locator('#ruletab').click();page.locator('[data-quick=pack]').click();assert '12 من 12' in page.locator('.repair-count').inner_text();page.locator('#lang').click();assert '12/12' in page.locator('.repair-count').inner_text();assert not errors,errors
 print('PASS actual pointer workflows, condition changes, evidence disclosure, Arabic dark mobile and rule repair; no JS errors. All external requests blocked.',flush=True)
 b.close()
