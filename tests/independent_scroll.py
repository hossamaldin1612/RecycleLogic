from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.route('https://fonts.googleapis.com/**',lambda r:r.abort())
    page.set_content((root/'index.html').read_text());page.locator('#skip-tour').click();page.locator('#more').click()
    for key in ['water','can','box','jar','paper','banana','shirt','battery','hot-charcoal','gas-canister']:
        page.locator(f'[data-item="{key}"]').click()
    def tops():return page.evaluate('[document.querySelector("#pickscroll").scrollTop,document.querySelector("#resultscroll").scrollTop,window.scrollY]')
    def reset():page.evaluate('document.querySelector("#pickscroll").scrollTop=0;document.querySelector("#resultscroll").scrollTop=0;window.scrollTo(0,0)');page.wait_for_timeout(100)
    n=0
    for lang in ['en','ar']:
        if page.locator('html').get_attribute('lang')!=lang:page.locator('#lang').click()
        for theme in ['light','dark']:
            if (page.locator('html').get_attribute('data-theme') or 'light')!=theme:page.locator('#theme').click()
            for width,height in [(1280,900),(1024,768),(768,900)]:
                page.set_viewport_size({'width':width,'height':height});page.wait_for_timeout(150);reset()
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                for ident in ['#pickscroll','#resultscroll']:
                    assert page.locator(ident).evaluate('(e)=>e.scrollHeight>e.clientHeight && getComputedStyle(e).overflowY==="auto"'),(width,ident)
                for index,ident in enumerate(['#pickscroll','#resultscroll']):
                    reset(); box=page.locator(ident).bounding_box();page.mouse.move(box['x']+box['width']/2,box['y']+min(box['height']/2,150));page.mouse.wheel(0,380);page.wait_for_timeout(280)
                    vals=tops(); assert vals[index]>100 and vals[1-index]==0 and vals[2]==0,(lang,theme,width,ident,vals)
                assert page.locator('#search').bounding_box()['y']<page.locator('#pickscroll').bounding_box()['y']
                assert page.locator('#more').bounding_box()['y']>=page.locator('#pickscroll').bounding_box()['y']+page.locator('#pickscroll').bounding_box()['height']-1
                n+=1
            for width in [320,390]:
                page.set_viewport_size({'width':width,'height':844});page.wait_for_timeout(100)
                assert page.locator('#pickscroll').evaluate('(e)=>getComputedStyle(e).overflowY==="visible"')
                assert page.locator('#resultscroll').evaluate('(e)=>getComputedStyle(e).overflowY==="visible"')
                assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
                assert page.locator('#jump').is_visible()
                n+=1
    page.set_viewport_size({'width':1280,'height':900});page.wait_for_timeout(100);reset()
    page.locator('#resultscroll').focus();page.keyboard.press('PageDown');page.wait_for_timeout(300);assert tops()[1]>0 and tops()[0]==0
    reset();page.locator('#pickscroll').focus();page.keyboard.press('PageDown');page.wait_for_timeout(300);assert tops()[0]>0 and tops()[1]==0
    page.locator('#search').fill('water');assert tops()[0]==0;page.locator('#search').fill('');reset()
    page.screenshot(path=str(root/'tests'/'independent-scroll-dark.png'))
    page.locator('#lang').click();page.locator('#theme').click();reset();page.screenshot(path=str(root/'tests'/'independent-scroll-light.png'))
    assert not errors,errors
    browser.close();print(f'PASS: {n} language/theme/viewport combinations, independent mouse wheel and keyboard scrolling, stationary search/expansion controls, mobile page flow, no JS errors.')
