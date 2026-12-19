from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=b.new_page(viewport={'width':1280,'height':900})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.route('https://fonts.googleapis.com/**',lambda r:r.abort())
    page.set_content((root/'index.html').read_text())
    page.locator('#skip-tour').click()
    rows=page.evaluate('RHData.items.filter(x=>x.paths.tad==="unknown").map(x=>({id:x.id,base:x.stateOf||x.id,group:x.practical.group}))')
    assert len(rows)==27
    for lang,theme,width in [('en','light',1280),('ar','dark',390)]:
        page.set_viewport_size({'width':width,'height':900})
        if page.locator('html').get_attribute('lang')!=lang:page.locator('#lang').click()
        if (page.locator('html').get_attribute('data-theme')=='dark')!=(theme=='dark'):page.locator('#theme').click()
        for row in rows:
            if page.locator('#clear').is_enabled():page.locator('#clear').click()
            page.locator('#search').fill(page.evaluate('(id)=>RHData.items.find(x=>x.id===id).name.en',row['base']))
            page.locator('[data-item="'+row['base']+'"]').click()
            if row['id']!=row['base']:page.locator('[data-picker-state="'+row['id']+'"]').click()
            assert page.locator('.group.'+row['group']).count()==1, row
            assert page.locator('.group .decision-action').is_visible(),row
            assert not page.locator('.group.unknown').count(),row
            assert page.locator('.group .item-evidence a').count()>=2,row
            assert page.evaluate('document.documentElement.scrollWidth <= innerWidth + 1'),row
            if row['group']=='alternative':assert page.locator('.group .practical-link a').count()>=1,row
        print(f'PASS {lang} {theme} {width}px: all 27 formerly unknown cases show a specific action, evidence and appropriate group.',flush=True)
    page.locator('#ruletab').click();page.locator('[data-quick=pack]').click();assert page.locator('.audit-head').is_visible();assert page.locator('.try-narrow').is_visible()
    assert not errors,errors
    print('PASS rule repair remains accessible; no JavaScript errors.',flush=True)
    b.close()
