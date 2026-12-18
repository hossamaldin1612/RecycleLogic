from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.route('https://fonts.googleapis.com/**',lambda r:r.abort())
    page.set_content((root/'index.html').read_text())
    assert page.locator('header .tabs .tab').count()==2
    page.locator('#skip-tour').click()
    states=page.evaluate('RHData.states')
    for base,options in states.items():
        page.locator('#search').fill('')
        if not page.locator(f'[data-item="{base}"]').count():
            page.locator('#more').click()
        page.locator(f'[data-item="{base}"]').click()
        for target in [options[1],options[0],options[1],options[0]]:
            picker=page.locator(f'[data-picker-state="{target}"]')
            assert picker.is_visible(),(base,target,'picker missing')
            picker.click()
            assert picker.get_attribute('aria-pressed')=='true'
            assert page.locator(f'[data-base="{base}"][data-picker-state]').count()==len(options)
            assert page.locator(f'[data-base="{base}"][data-state]').count()==len(options)
            assert page.locator('#count').inner_text()=='1 selected'
            other=next(x for x in options if x!=target)
            page.locator(f'[data-state="{other}"]').click()
            assert page.locator(f'[data-picker-state="{other}"]').get_attribute('aria-pressed')=='true'
            assert page.locator(f'[data-state="{target}"]').is_visible()
        page.locator('#clear').click()
    page.locator('#search').fill('water');page.locator('[data-item=water]').click();page.locator('[data-picker-state=wetpet]').click();page.locator('#search').fill('can');page.locator('[data-item=can]').click();page.locator('#search').fill('');
    page.locator('[data-state=water]').click();assert page.locator('#count').inner_text()=='2 selected'
    page.locator('#ruletab').click();assert page.locator('#ruleview').is_visible();page.locator('#sorttab').click();assert page.locator('#count').inner_text()=='2 selected'
    page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(root/'tests'/'header-light.png'))
    for language in ['en','ar']:
        if language=='ar': page.locator('#lang').click()
        for theme in ['light','dark']:
            if theme != (page.locator('html').get_attribute('data-theme') or 'light'):page.locator('#theme').click()
            for width in [320,390,768,1280]:
                page.set_viewport_size({'width':width,'height':900});assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'),(width,language,theme)
                assert page.locator('#sorttab').is_visible() and page.locator('#ruletab').is_visible()
                assert page.locator('[data-picker-state=wetpet]').is_visible()
                for s in ['#sorttab','#ruletab','#lang','#theme']:
                    r=page.locator(s).bounding_box();assert r['x']>=0 and r['x']+r['width']<=width+1,(s,width,language,theme,r)
    page.set_viewport_size({'width':390,'height':844});page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(root/'tests'/'header-mobile-dark.png'))
    assert not errors,errors
    browser.close()
    print(f'PASS: {len(states)} reversible state groups, both controls retained, 88 state changes attempted across picker/results, multi-item persistence, navigation, 16 language/theme/viewport combinations; no JS errors.')
