from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900})
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.route('https://fonts.googleapis.com/**',lambda r:r.abort())
    page.set_content((root/'index.html').read_text());page.locator('#skip-tour').click()
    page.locator('[data-item=water]').click()
    n=0
    for lang in ('en','ar'):
        if page.locator('html').get_attribute('lang')!=lang:page.locator('#lang').click()
        for theme in ('light','dark'):
            if (page.locator('html').get_attribute('data-theme') or 'light')!=theme:page.locator('#theme').click()
            for width in (320,390,768,1280):
                page.set_viewport_size({'width':width,'height':900})
                for tab in ('#ruletab','#sorttab'):
                    page.locator(tab).click();page.wait_for_timeout(170)
                    assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),(lang,theme,width)
                    assert page.locator('header').evaluate('(el)=>getComputedStyle(el).direction')=='ltr'
                    assert page.locator('main').evaluate('(el)=>getComputedStyle(el).direction')==('rtl' if lang=='ar' else 'ltr')
                    brand,sort,rule,theme_btn,lang_btn=[page.locator(s).bounding_box() for s in ('.brand','#sorttab','#ruletab','#theme','#lang')]
                    assert brand['x']<theme_btn['x']<lang_btn['x'],(lang,theme,width)
                    assert sort['x']<rule['x'],(lang,theme,width)
                    if width>760:
                        assert 0<=sort['x']-(brand['x']+brand['width'])<=32,(lang,width,brand,sort)
                        assert rule['x']+rule['width']<=theme_btn['x']
                    for r in (brand,sort,rule,theme_btn,lang_btn):assert r['x']>=0 and r['x']+r['width']<=width+1
                    bg=page.locator(tab).evaluate('(el)=>getComputedStyle(el).backgroundColor')
                    fg=page.locator(tab).evaluate('(el)=>getComputedStyle(el).color')
                    assert bg==('rgb(40, 40, 43)' if theme=='dark' else 'rgb(255, 255, 240)'),(theme,bg)
                    assert fg==('rgb(255, 255, 240)' if theme=='dark' else 'rgb(44, 95, 52)'),(theme,fg)
                    n+=1
                assert page.locator('#count').inner_text() in ('1 selected','1 مختارة','1 محددة','تم اختيار 1') or page.locator('[data-item=water]').get_attribute('aria-pressed')=='true'
                if width==1280 and lang=='en' or width==390 and lang=='ar':
                    page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(root/'tests'/f'nav-{lang}-{theme}.png'))
    assert not errors,errors
    browser.close();print(f'PASS: {n} header checks across both active tabs, both themes, both languages, four widths; fixed LTR header, RTL Arabic content, computed active colors, left alignment, no overflow or JS errors; selection preserved.')
