from pathlib import Path
import json
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.route('https://fonts.googleapis.com/**',lambda r:r.abort())
    page.set_content((root/'index.html').read_text())
    page.locator('#skip-tour').click()
    # Intercept the generated Blob, avoiding Chromium's repeated-download throttling.
    # Actual file download is independently covered by refined_browser.py.
    page.evaluate("""() => {URL.createObjectURL = blob => {window.lastBlob=blob; return 'blob:regression-test'}; HTMLAnchorElement.prototype.click=function(){};}""")
    def export():
        if not page.locator('#export').is_visible():page.locator('#researchtitle').click()
        page.locator('#export').click()
        return page.evaluate('async () => JSON.parse(await window.lastBlob.text())')
    page.locator('[data-item=water]').click()
    page.locator('[data-item=can]').click()
    page.locator('[data-item=box]').click()
    assert page.locator('#nextcompare').is_visible()
    n=page.evaluate('RuleEngine.plan(RHData.items.filter(x=>["water","can","box"].includes(x.id)),RHData.items).comparisons.length')
    for i in range(n):
        expected=page.evaluate(f'''(()=>{{let c=RuleEngine.plan(RHData.items.filter(x=>["water","can","box"].includes(x.id)),RHData.items).comparisons[{i}];return [c.a.id,c.b.id,c.p?.id||c.kind]}})()''')
        v=export();assert v['version']=='14' and v['comparison']==expected and v['comparisonIndex']==i and v['comparisonCount']==n and v['view']=='sort',v
        page.locator('#nextcompare').click()
    print(f'PASS: all {n} comparison exports match the current carousel selection, including wrap-around.')
    page.locator('#nextcompare').click();page.locator('#ruletab').click();page.locator('[data-quick=pack]').click();v=export();assert v['view']=='rule' and v['comparisonIndex']==1 and v['rule']['first']=='pack' and v['audit'];print('PASS: combined sorting snapshot and completed rule audit export.')
    page.locator('#sorttab').click();page.locator('#clear').click();v=export();assert v['comparison'] is None and v['comparisonIndex'] is None and not v['selected'];print('PASS: cleared sorting snapshot has no stale comparison.')
    for language in ('en','ar'):
        if page.locator('html').get_attribute('lang')!=language:page.locator('#lang').click()
        for id in ('phone','tablet','laptop'):
            page.locator('#clear').click() if page.locator('#clear').is_enabled() else None
            page.locator('#search').fill(page.evaluate(f'RHData.items.find(x=>x.id==={json.dumps(id)}).name.en'))
            page.locator(f'[data-item={id}]').click()
            assert page.locator('.safety-banner').is_visible()
            assert page.locator('.group.special').count()==1
            assert page.locator('.decision-action').is_visible()
            page.locator('.item-evidence summary').click();assert page.locator('.item-evidence a[href="tel:800555"]').is_visible()
        page.locator('#clear').click();page.locator('#search').fill('foil');page.locator('[data-item=foil]').click();assert page.locator('.group.alternative').count()==1
        page.locator('.item-evidence summary').click();assert page.locator('.item-evidence a[href="tel:800555"]').is_visible()
        assert page.locator('#researchbody a[href="https://doi.org/10.1016/j.jenvman.2018.11.061"]').count()==1
        assert page.locator('#researchbody a[href="https://doi.org/10.1080/23251042.2026.2721636"]').count()==1
    print('PASS: bilingual battery-device warnings, unresolved-item contacts and research references.')
    assert not errors,errors
    print('PASS: no JavaScript errors in V14 regression checks. External fonts blocked.')
    browser.close()
