from playwright.sync_api import sync_playwright,expect
from os import environ
import json
base=environ.get('BASE_URL','http://127.0.0.1:4173/')
pages=['','monitoring/','ask-kavo/','pricing/','tools/','ai-connector/','login/','signup/']
errors=[]
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=environ.get('CHROME_PATH','/usr/bin/chromium'))
    c=browser.new_context(reduced_motion='reduce',permissions=['clipboard-read','clipboard-write'])
    p=c.new_page()
    p.set_default_timeout(3500)
    p.on('pageerror',lambda e:errors.append(e))
    p.on('response',lambda r:errors.append((r.url,r.status)) if r.status>=400 else None)
    def goto(path=''):
        r=p.goto(base+path)
        assert r.ok,(r.status,path)
        p.evaluate('document.fonts.ready')
    def clip():return p.evaluate('navigator.clipboard.readText()')
    for path in pages:
        goto(path)
        assert p.locator('[rel=canonical]').get_attribute('href').endswith('/MyKavo-Redesign-2027/'+path)
        data=json.loads(p.locator('script[type="application/ld+json"]').text_content())
        assert data['@graph'][1]['description']==p.locator('meta[name=description]').get_attribute('content')
        assert p.locator('h1').count()==1
        links=p.locator('a').evaluate_all('(ls)=>ls.map(a=>a.href)')
        assert set(base+i for i in pages)<=set(links)
        for l in links:
            assert l.split('#')[0] in [base+i for i in pages] or l.startswith('https://mykavo.app/'),l
        for image in p.locator('img[loading="lazy"]').all():
            image.scroll_into_view_if_needed()
        p.wait_for_function('[...document.images].every(i=>i.naturalWidth>0)')
        for w in [320,375,390,412,520,700,701,768,800,801,912,1024,1041,1120,1280,1440,1920]:
            p.set_viewport_size({'width':w,'height':880})
            layout=p.evaluate('''() => {
             const nav=document.querySelector('#navigation');
             const box=s=>document.querySelector(s).getBoundingClientRect()
             const items=[...nav.querySelectorAll('a')].filter(a=>a.offsetWidth)
             return [document.documentElement.scrollWidth,innerWidth,items.some(a=>a.offsetHeight>30),box('header').height,box('h1').height]
            }''')
            if not path:
                for i in range(4):
                    fit = p.evaluate('''() => {
                    const els=[...document.querySelectorAll('.screen, .assistant, .stats, .ask-next, .window')];
                    const over=els.filter(el=>el.scrollHeight>el.clientHeight+1 || el.scrollWidth>el.clientWidth+1);
                    document.querySelector('#next').click();
                    return over.map(e=>e.className);
                    }''')
                    if fit:errors.append(('demo overflow',w,i,fit))
            if layout[0]>layout[1] or layout[2]:errors.append((path,w,layout))
        print('Layout/links',path or '/',flush=True)
    for w in (390,1390):
        p.set_viewport_size({'width':w,'height':860})
        goto()
        if w==390:
            p.click('.menu')
            expect(p.locator('#navigation')).to_be_visible()
            p.keyboard.press('Escape')
            expect(p.locator('#navigation')).to_be_hidden()
            p.click('.menu')
            p.click('#navigation a[href*="pricing"]')
            expect(p).to_have_url(base+'pricing/')
            goto()
        p.click('#demo')
        expect(p.locator('#play')).to_have_attribute('aria-label','Pause walkthrough')
        p.click('#play')
        expect(p.locator('#play')).to_have_attribute('aria-label','Play walkthrough')
        p.click('#next')
        expect(p.locator('#load-time')).to_have_text('4.6 s')
        p.click('#prev')
        expect(p.locator('#load-time')).to_have_text('1.4 s')
        p.click('.ask-next')
        p.click('.ask-next')
        expect(p.locator('.reply')).to_contain_text('WebP')
        p.focus('.player input')
        p.keyboard.press('End')
        expect(p.locator('.reply')).to_contain_text('faster')
        p.keyboard.press('Home')
        expect(p.locator('.reply')).to_contain_text('online')
        p.click('.copy .button:first-child')
        expect(p).to_have_url(base+'signup/')
        expect(p.locator('.auth a.button')).to_have_attribute('href','https://mykavo.app/signup?provider=google')
        p.click('.toggle a')
        expect(p.locator('.auth a.button')).to_have_attribute('href','https://mykavo.app/login')
        goto()
        p.locator('.cards .card').nth(2).click()
        expect(p.locator('.monitor-panel:visible')).to_contain_text('Missing titles')
        for i in range(6):
            p.locator('.choices button').nth(i).click()
            expect(p.locator('.monitor-panel').nth(i)).to_be_visible()
        goto('ask-kavo/')
        for i in range(3):
            p.locator('.prompt').nth(i).click()
            expect(p.locator('.answer').nth(i)).to_be_visible()
        goto('pricing/')
        p.locator('summary').first.click()
        expect(p.locator('details p').first).to_be_visible()
        goto('tools/')
        p.fill('[name="titleText"]','Fish & <Chips>')
        p.click('.tool:visible button')
        assert 'Fish &amp; &lt;Chips&gt;' in clip()
        p.click('[data-id="utm"]')
        p.fill('#utm-tool [name="url"]','https://example.com/shop?a=b#frag')
        for key,s in [('source','email'),('medium','web'),('campaign','test name')]:
            p.fill('[name="utm_'+key+'"]',s)
        p.click('.tool:visible button')
        assert clip()=='https://example.com/shop?a=b&utm_source=email&utm_medium=web&utm_campaign=test+name#frag',clip()
        p.click('[data-id="robots"]')
        p.fill('[name="paths"]','/one/\ntwo/')
        p.fill('[name="sitemap"]','https://example.com/sitemap.xml')
        p.click('.tool:visible button')
        assert clip()=='User-agent: *\nDisallow: /one/\nDisallow: /two/\n\nSitemap: https://example.com/sitemap.xml',clip()
        goto('ai-connector/')
        for k in ['claude','chatgpt']:
            p.click('[data-id='+k+']')
            p.click('.copy-prompt:visible')
            assert clip()==p.locator('blockquote:visible').inner_text()
        print('Interactions',w,flush=True)
    browser.close()
    assert not errors,errors
    print('All checks passed')
