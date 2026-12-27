"""Build the eight static pages for GitHub Pages, with project-relative URLs."""
from pathlib import Path
from html import escape
from random import Random
import json
import art

OUT = Path(__file__).parent / 'docs'
SOURCE = 'https://mykavo.app'
PAGES = {
    '': ('Home', 'MyKavo provides 24/7 AI website monitoring for uptime, speed, SEO and security. Ask Kavo, your AI site engineer, what went wrong and how to fix it.'),
    'monitoring': ('Monitoring', 'Explore website monitoring with MyKavo, from uptime and performance to security and search.'),
    'ask-kavo': ('Site Engineer', 'Ask Kavo to explain the issues affecting your site and guide you through a fix.'),
    'pricing': ('Pricing', 'Explore MyKavo Free, Pro, and Agency plans.'),
    'tools': ('Free tools', 'Create a search snippet, build campaign links, and generate a robots.txt file right in your browser.'),
    'ai-connector': ('Claude & ChatGPT', 'Explore ways to work with your website data in Claude and ChatGPT.'),
    'login': ('Log in', 'Continue to MyKavo to log in to your dashboard.'),
    'signup': ('Start free', 'Start free with MyKavo and monitor your website.'),
}
NAV = list(PAGES)[1:6]
def icon(name):
    return f'<svg class="icon" aria-hidden="true"><use href="{base}assets/icons.svg#{name}"/></svg>'

def link(page):
    return base + (page+'/' if page else '')

def button(label, href, symbol='arrow-right', secondary=False):
    return f'<a class="button {"secondary" if secondary else ""}" href="{href}">{label}{icon(symbol) if symbol else ""}</a>'

def logo():
    return f'<a href="{link("")}" class="brand" aria-label="MyKavo home"><img src="{base}assets/mark.png" width="36" height="34" alt="">MyKavo</a>'

def nav():
    anchors = ''
    for page in NAV:
        beta = '<span class="beta">Beta</span>' if page=='ask-kavo' else ''
        attrs = 'aria-current="page"' if page==slug else ''
        anchors += f'<a href="{link(page)}" {attrs}>{PAGES[page][0]}{beta}</a>'
    return f'''<header><div class="wrap header-inner">{logo()}
      <nav aria-label="Main" id="navigation">{anchors}<a class="mobile-login" href="{link('login')}">Log in</a></nav>
      <div class="actions"><a class="login" href="{link('login')}">Log in</a>
      {button('Start free',link('signup'),'arrow-up-right')}
      <button class="menu" aria-controls="navigation" aria-expanded="false" aria-label="Toggle menu">{icon('menu')}{icon('x')}</button></div></div></header>'''

def footer():
    links = ''.join(f'<a href="{link(p)}">{PAGES[p][0]}</a>' for p in NAV+['login','signup'])
    return f'''<footer><div class="wrap foot">{logo()}<nav aria-label="Footer">{links}</nav></div>
      <div class="wrap bottom"><span>© MyKavo</span><button id="motion">Pause motion</button><a href="#top">Back to top ↑</a></div></footer>'''

def garden():
    return '''<div class="garden" aria-hidden="true"><div class="mill"><div class="sails"></div></div></div>'''

def sky():
    return '''<div class="sky" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i>
      <b></b><b></b><b></b><b></b><b></b></div>'''

def eyebrow(text):
    return f'<span class="eyebrow">{text}</span>'

def headline(title, description='', label=''):
    return f'''<section class="intro">{sky()}<div class="wrap">{eyebrow(label) if label else ''}
      <h1>{title}</h1><p>{description}</p></div></section>'''

def cta():
    return f'''<section class="cta">{sky()}{garden()}<div class="wrap"><img alt="" src="{base}assets/buddy.png" width="120" height="111">
       <h2>Put Kavo on watch.</h2><p>Start with one website. Upgrade when you need more.</p>{button('Start free',link('signup'))}</div></section>'''

def chart(series,color):
    pts=' '.join(f'{x*10},{val}' for x,val in enumerate(series))
    width=(len(series)-1)*10
    return f'''<svg aria-hidden="true" viewBox="0 0 {width} 56" preserveAspectRatio="none" class="plot">
      <defs><linearGradient id="{color}" x1="0" x2="0" y1="0" y2="1"><stop stop-color="currentColor" stop-opacity=".22"/><stop offset="100%" stop-color="currentColor" stop-opacity=".01"/></linearGradient></defs>
      <polygon fill="url(#{color})" points="0,56 {pts} {width},56"/>
      <polyline points="{pts}" stroke="currentColor" stroke-width="2" vector-effect="non-scaling-stroke" fill="none" stroke-linejoin="round"/></svg>'''

def dashboard():
    speed=chart([35,32,37,30,32,31,22,27,24,35,26,28,30,32,31,29,27,22,33,31,27,26,32,28,29,24,14,18,10,7],'speed')
    seo=chart([39,39,34,34,32,34,30,31,28,23,27,26,22,25,26,22,19,23,24,23,19,13,13,11,13,10,8,10,9,6],'seo')
    bars='<div class="bars" aria-hidden="true"></div>'
    rows=''.join(f'<div class="check-row">{icon(symbol)}<span>{name}</span><strong>{value}</strong></div>' for symbol,name,value in [
      ('shield-check','SSL certificate','Valid'),('search','Search indexing','Enabled'),('globe','Domain renewal','178 days')])
    return f'''<div class="product" id="walkthrough" role="region" aria-label="MyKavo interactive product demo">
      <div class="mascot" aria-hidden="true"><img src="assets/buddy.png" width="160" height="148" alt=""><i></i></div>
      <div class="window">
       <div class="dash-head"><span class="dash-brand"><img src="assets/mark.png" width="27" height="25" alt="">MyKavo</span>
       <span class="app-site">{icon('globe')}example.com</span>
       <span class="example-tag">Demo</span><span class="userpic">JD</span></div>
       <div class="screen">
        <div class="report">
         <div class="report-title">Site overview <span>{icon('calendar-days')} Last 24 hours</span></div>
         <div class="stats">
          <div class="uptime"><span>{icon('activity')}Uptime</span><b>99.99%</b>{bars}</div>
          <div class="speed"><span>{icon('zap')}Load time</span><b id="load-time">1.4 s</b>{speed}</div>
          <div class="seo"><span>{icon('search')}SEO score</span><b>96<small>/100</small></b>{seo}</div>
         </div>
         <div class="checks"><strong>Recent checks</strong>{rows}</div>
         <div class="issue" hidden><span>{icon('triangle-alert')}Slow homepage</span><strong>hero.png <span>3.2 s</span></strong><div><i></i></div><strong>Other resources <span>1.4 s</span></strong><div><i></i></div></div>
        </div>
        <div class="assistant">
         <div class="report-title"><img src="assets/mark.png" alt="" width="26" height="24">Ask Kavo {icon('sparkles')}</div>
         <div class="conversation" aria-live="off">
          <p class="question">How’s my website doing?</p>
          <div class="reply"><strong>Your site is online.</strong><p>It loads in 1.4 seconds. Your SSL certificate is valid and search engines can reach your pages.</p></div>
         </div>
         <button class="ask-next">Check performance {icon('arrow-right')}</button>
        </div>
       </div>
       <div class="player">
        <button aria-label="Play walkthrough" id="play">{icon('play')}{icon('pause')}</button>
        <span class="time">0:00 / 0:24</span>
        <input type="range" min="0" max="24" step="0.1" value="0" aria-label="Walkthrough position in seconds">
        <span id="chapter">Site overview</span>
        <button aria-label="Previous scene" id="prev">{icon('chevron-left')}</button><button aria-label="Next scene" id="next">{icon('chevron-right')}</button>
       </div>
      </div>
    </div>'''

def cards():
    cards=''
    for idx,artwork in enumerate(['server','bolt','lens','shield']):
        symbol,name,desc,*rest=features[idx]
        cards+=f'''<a class="card" href="{link('monitoring')}#{symbol}">
         <img src="assets/{artwork}.png" width="72" height="72" alt=""><h3>{name} {icon('arrow-up-right')}</h3><p>{desc}</p></a>'''
    return f'''<section class="wrap section center reveal" id="categories">{eyebrow('Website monitoring')}<h2>Know what needs your attention.</h2>
         <div class="cards features">{cards}</div>{button('Explore all checks',link('monitoring'),'arrow-right',True)}</section>'''

features=[
    ('activity','Uptime','Know when your site stops responding and when it comes back online.','Availability','99.98%','Check whether the outage affects just one page or the whole site. Compare the first failure with your deployment history.'),
    ('gauge','Performance','See when pages slow down and find what’s making visitors wait.','Page load time','1.4 s','Compare how long the server takes to respond with how long it takes to load images and scripts. Start with the slowest resource.'),
    ('search','SEO','Spot missing titles, broken links, and pages search engines can’t reach.','Missing titles','3 pages','Review the affected URLs. Give each page a title that describes its content and check that the rendered HTML includes it.'),
    ('shield-check','Security','Find weak spots in your site’s security settings and learn how to close them.','HTTPS redirect','Active','Check that the HTTP version of each page redirects to its HTTPS equivalent and that all page resources use HTTPS.'),
    ('lock-keyhole','SSL certificates','Keep an eye on certificate expiry dates to avoid browser warnings.','Certificate expires in','46 days','Check your hosting provider’s renewal settings and verify that the certificate covers both your root domain and www.'),
    ('globe','Domains','Stay ahead of domain renewals and catch changes that can take your site offline.','Domain expires in','178 days','Confirm auto-renewal is enabled with your registrar, check the billing method and verify the renewal contact.'),
]

prompts=[
  ('Why is my homepage slow?', 'The main image takes 3.2 seconds to load.', 'It’s a 3 MB PNG displayed at just 800 pixels wide. Export a WebP at the size you need, add responsive variants, and avoid lazy-loading this image above the fold. Then measure the page again.'),
  ('Why did my site go down?', 'Your server returned a 502 after the latest deploy.', 'The gateway could not get a valid response from your app. Check the app logs at the time of the deploy, confirm the service started, and verify the port your proxy uses.'),
  ('How can I improve my SEO?', 'Three product pages have the same title.', 'Write a unique title for each product using its name and most useful differentiator. Update the page template, then check the titles in the rendered HTML.'),
]

def chat():
    choices=''.join(f'<button class="prompt" aria-pressed="{str(i==0).lower()}">{p[0]}</button>' for i,p in enumerate(prompts))
    answers=''.join(f'<div class="answer" {"" if i==0 else "hidden"}><b>{p[1]}</b><p>{p[2]}</p></div>' for i,p in enumerate(prompts))
    return f'''<article class="chat panel"><div class="panel-heading"><img src="{base}assets/mark.png" alt="" width="26" height="24">Ask Kavo<span>Example</span></div>
      <div class="prompts">{choices}</div><div aria-live="polite">{answers}</div></article>'''

def home():
    return f'''<section class="hero">
      <div class="skyline">{sky()}{garden()}</div>
      <div class="wrap copy">
      <a class="status" href="{link('monitoring')}"><span></span>24/7 website monitoring {icon('chevron-right')}</a>
      <h1>Your website’s<br>AI site <em>engineer<svg aria-hidden="true" viewBox="0 0 340 28" preserveAspectRatio="none"><path d="M5 22Q150 -4 332 17Q202 8 12 27Z" fill="#ffcd00"/></svg></em>.</h1>
      <p>MyKavo monitors uptime, speed, SEO, and security.<br> Ask Kavo what went wrong and how to fix it.</p>
      <div class="row">{button('Start free',link('signup'))}<button class="button secondary" id="demo">{icon('circle-play')}Watch demo</button></div>
      </div>{dashboard()}
     </section>
     {cards()}
     <section class="band"><div class="wrap section split reveal"><div>{eyebrow('Site Engineer · Beta')}<h2>From alert to answer.</h2><p>Ask Kavo about a slow page or a sudden outage. Get an explanation based on your site’s checks and a clear next step. Pick a question to try it.</p>{button('Meet your site engineer',link('ask-kavo'))}</div>{chat()}</div></section>
     <section class="wrap section center reveal">{eyebrow('Tools & integrations')}<h2>Work where you want.</h2>
     <div class="pair"><a class="card" href="{link('tools')}"><div class="illustration tools-art"><div>{icon('search')}<i></i>{icon('arrow-right')}</div><img alt="" width="88" height="88" src="assets/lens.png"></div><h3>Free website tools {icon('arrow-up-right')}</h3><p>Preview search results, build campaign links, and generate a robots.txt file in your browser.</p></a>
     <a class="card" href="{link('ai-connector')}"><div class="illustration ai-art"><span>{icon('messages-square')}</span><i></i><img src="assets/mark.png" width="76" height="70" alt=""><i></i><span>{icon('sparkles')}</span></div><h3>Claude & ChatGPT {icon('arrow-up-right')}</h3><p>Bring MyKavo’s monitoring data into your AI assistant to investigate issues and plan fixes.</p></a></div></section>
     {faq(QUESTIONS)}
     {cta()}'''

QUESTIONS=[
    ('What does MyKavo monitor?', 'MyKavo checks your site’s availability, load times, search visibility, and security. It also tracks domain and SSL certificate expiry.'),
    ('What can I ask Kavo?', 'Ask about a specific change, like why your homepage got slower after an update. Kavo uses the checks on your site to explain likely causes and suggest a fix.'),
    ('Do I need to write code?', 'You can review monitoring results and ask questions in plain language. Some fixes, like changing server settings, may need help from a developer.'),
    ('Can I try MyKavo for free?', 'Yes. Start with the Free plan and upgrade to Pro or Agency when you need more.'),
]

def monitoring():
    choices,panels='',''
    for i,(symbol,name,desc,metric,score,action) in enumerate(features):
        choices+=f'<button aria-pressed="{str(not i).lower()}" data-id="{symbol}">{icon(symbol)}{name}</button>'
        panels+=f'''<div class="monitor-panel panel" {"" if i==0 else "hidden"}><div class="panel-heading">{icon(symbol)}{name}<span>Example report</span></div>
        <p>{desc}</p><div class="result"><div><small>{metric}</small><strong>{score}</strong></div>{icon(symbol)}</div>
        <h3>What to check</h3><p>{action}</p></div>'''
    return headline('Website <em>monitoring.</em>', 'Explore the checks that keep your website healthy. Choose a category to see an example report.', 'On watch 24/7')+f'''<section class="wrap explorer tabs"><div class="choices">{choices}</div><div aria-live="polite" class="panels">{panels}</div></section>'''+cta()

def engineer():
    return headline('Meet your <em>site engineer.</em>', 'Ask Kavo about your website in plain language. Try an example below to see how Kavo turns a finding into a fix.', 'Ask Kavo · Beta')+f'''<section class="wrap split engineer"><div class="portrait"><img src="{base}assets/buddy.png" alt="Kavo wearing a little orange and white hat"><img src="{base}assets/laptop.svg" alt=""></div>{chat()}</section>
      <section class="center section wrap">{eyebrow('Your website')}<h2>Have a question <em>for Kavo?</em></h2>{button('Open Site Engineer',SOURCE+'/ask-kavo','arrow-up-right')}</section>'''

def pricing():
    plans=[
      ('Free','0','Get to know MyKavo with your first website.','Start free',link('signup')),
      ('Pro','20','Keep a business website healthy as it grows.','Explore Pro',SOURCE+'/pricing'),
      ('Agency','79','Look after websites for multiple clients.','Explore Agency',SOURCE+'/pricing'),
    ]
    badges = {'Free': 'coin', 'Pro': 'gem', 'Agency': 'crown'}
    cols=''.join(f'''<article class="plan panel"><span class="tier">{name}<img src="{base}assets/{badges[name]}.svg" alt="" width="48" height="48"></span><h2>${price}<small> / month</small></h2><p>{copy}</p>{button(label,href,'arrow-right' if name=='Free' else 'arrow-up-right',name!='Pro')}</article>''' for name,price,copy,label,href in plans)
    return headline('Plans for <em>every stage.</em>', 'Start free and upgrade when your website needs more.', 'Pricing')+f'''<section class="wrap center prices"><div class="cards">{cols}</div><p>Regular monthly prices. <a class="text-link" href="{SOURCE}/pricing">See current offers and plan limits {icon('arrow-up-right')}</a></p></section>'''+faq([
      ('Can I start for free?',f'Yes. <a href="{link("signup")}">Start free</a> and add your site. You can upgrade later from MyKavo.'),
      ('Where can I compare exact plan limits?', f'Visit <a href="{SOURCE}/pricing">MyKavo’s live pricing page</a> for the latest site limits, features, and billing options.'),
      ('Where do I manage an existing plan?',f'<a href="{link("login")}">Log in</a> to MyKavo to manage your subscription and billing details.')])+cta()

def faq(items):
    return '<section class="faq wrap section"><h2>Common questions</h2>'+''.join(f'<details><summary>{q}{icon("plus")}</summary><p>{a}</p></details>' for q,a in items)+'</section>'

def tools():
    return headline('Free <em>website tools.</em>', 'Three tools you can use right here. Your input stays in this browser.', 'Kavo’s toolbox')+f'''
    <section class="wrap explorer tabs tools"><div class="choices">
      <button data-id="snippet" aria-pressed="true">{icon('search')}Search preview</button>
      <button data-id="utm" aria-pressed="false">{icon('link')}UTM builder</button>
      <button data-id="robots" aria-pressed="false">{icon('bot')}Robots.txt</button></div>
    <div class="panels">
     <form class="panel tool" id="snippet-tool"><h3>Search result preview</h3><p>See how your page could look in search and copy its HTML tags.</p>
       <label>Page title<input name="titleText" required maxlength="150" value="MyKavo – Website monitoring"></label>
       <label>Page URL<input name="url" type="url" required value="https://mykavo.app/"></label>
       <label>Meta description<textarea name="description" rows="3" required maxlength="400">Monitor your website’s uptime, speed, SEO and security with MyKavo.</textarea></label>
       <div class="snippet"><small></small><b></b><p></p></div>
       <button class="button">Copy HTML {icon('copy')}</button></form>
     <form class="panel tool" id="utm-tool" hidden><h3>Campaign URL builder</h3><p>Add tracking parameters to a link for your next campaign.</p>
       <label>Destination URL<input type="url" name="url" placeholder="https://example.com" required></label>
       <label>Source<input name="utm_source" placeholder="newsletter" required></label>
       <label>Medium<input name="utm_medium" placeholder="email" required></label>
       <label>Campaign<input name="utm_campaign" placeholder="spring-sale" required></label>
       <output>Enter the destination URL.</output><button class="button">Copy URL {icon('copy')}</button></form>
     <form class="panel tool" id="robots-tool" hidden><h3>Robots.txt generator</h3><p>Set crawler rules for your site. Crawl rules do not protect private content.</p>
       <label>Paths to disallow, one per line<textarea name="paths" rows="3" placeholder="/admin/"></textarea></label>
       <label>Sitemap URL (optional)<input type="url" name="sitemap" placeholder="https://example.com/sitemap.xml"></label>
       <output></output><button class="button">Copy robots.txt {icon('copy')}</button></form>
     </div></section><div class="wrap center more">{button('All MyKavo tools',SOURCE+'/tools','arrow-up-right',True)}</div>'''+cta()

def connector():
    items=''
    for i,(name,prompt) in enumerate([('Claude','Review my latest website checks. Group open issues by visitor impact and give me a plan to fix the top three.'),('ChatGPT','Compare my recent uptime and performance results. What changed, and which pages should I investigate first?')]):
        items+=f'''<div class="panel" {"" if not i else "hidden"}><h3>MyKavo in {name}</h3><p>Open MyKavo’s connector guide, select {name}, and follow the setup steps for your account. Once connected, try asking this in {name}.</p><blockquote>{prompt}</blockquote><button class="text-link copy-prompt">Copy prompt {icon('copy')}</button></div>'''
    return headline('Kavo meets <em>Claude & ChatGPT.</em>', 'Ask about your website’s health in the AI assistant you already use.', 'AI connector')+f'''<section class="wrap connector tabs">
        <div class="choices"><button data-id="claude" aria-pressed="true">{icon('sparkles')}Claude</button><button data-id="chatgpt" aria-pressed="false">{icon('messages-square')}ChatGPT</button></div>
        <div class="panels">{items}</div>
        <div class="center">{button('Open connector guide',SOURCE+'/ai-connector','arrow-up-right')}</div></section>'''+cta()

def auth(signup):
    heading = 'Start <em>free.</em>' if signup else 'Welcome <em>back.</em>'
    desc = 'Create your account with Google to start monitoring your website.' if signup else 'Log in to check your websites, review alerts, and ask Kavo for help.'
    label,route = ('Continue with Google','/signup?provider=google') if signup else ('Log in to MyKavo','/login')
    toggle = f'Already have an account? <a href="{link("login")}">Log in</a>' if signup else f'New to MyKavo? <a href="{link("signup")}">Start free</a>'
    return f'''<section class="auth">{sky()}{garden()}<div class="panel"><img src="{base}assets/buddy.png" width="70" height="80" alt="Kavo">
       <h1>{heading}</h1><p>{desc}</p>{button(label,SOURCE+route,'arrow-up-right')}
       <small>{icon("lock-keyhole")} Secure sign-in on mykavo.app</small><div class="toggle">{toggle}</div></div></section>'''

SITE = 'https://dakshu007.github.io/MyKavo-Redesign-2027/'
# Focus phrase, primary keyword, secondary keywords. Keep these aligned with visible copy.
TERMS = {
    '': ('AI website monitoring','website monitoring','AI site engineer, uptime monitoring, website performance, SEO monitoring'),
    'monitoring': ('website health monitoring','uptime monitoring','page speed, SEO checks, SSL expiry, security checks'),
    'ask-kavo': ('AI site engineer','Ask Kavo','website troubleshooting, site performance'),
    'pricing': ('MyKavo pricing','website monitoring plans','MyKavo Free, Pro, Agency'),
    'tools': ('free website tools','SEO tools','search preview, campaign URL builder, robots.txt generator'),
    'ai-connector': ('MyKavo AI connector','website monitoring with AI','Claude, ChatGPT, MyKavo integration'),
    'login': ('MyKavo login','MyKavo dashboard','account access'),
    'signup': ('MyKavo signup','start free','website monitoring account'),
}

def absolute(key):
    return SITE+(key+'/' if key else '')

def save_json(path,data):
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')

def guides():
    summary = 'MyKavo monitors website uptime, performance, SEO and security. Ask Kavo, the AI site engineer, explains issues and suggests fixes.'
    pages = [{'name':v[0],'url':absolute(k),'description':v[1]} for k,v in PAGES.items()]
    text = '# MyKavo\n\n> '+summary+'\n\nThe interactive demo uses example data. Account access and billing are handled at https://mykavo.app/.\n\n## Pages\n\n'
    text += ''.join(f"- [{p['name']}]({p['url']}): {p['description']}\n" for p in pages)
    text += '\n## Reference\n\n- [Product facts and frequently asked questions]('+SITE+'product.json)\n'
    (OUT/'llms.txt').write_text(text)
    save_json(OUT/'product.json',dict(name='MyKavo',summary=summary,pages=pages,
        checks=[dict(name=f[1],description=f[2]) for f in features],
        questions=[dict(question=q,answer=a) for q,a in QUESTIONS],
        pricingSource=SOURCE+'/pricing',demoData='Illustrative only'))
    catalog={'specVersion':'0.9','entries':[{
        'identifier':'urn:air:dakshu007.github.io:mykavo:product',
        'displayName':'MyKavo website monitoring guide',
        'type':'application/json','url':SITE+'product.json',
        'representativeQueries':['What does MyKavo monitor?', 'How does Ask Kavo help fix my website?', 'Which free website tools does MyKavo offer?']
    }]}
    (OUT/'.well-known').mkdir(exist_ok=True)
    save_json(OUT/'.well-known/ai-catalog.json',catalog)
    (OUT/'robots.txt').write_text('User-agent: *\nAllow: /\n\nSitemap: '+SITE+'sitemap.xml\n')
    sitemap = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sitemap += ''.join(f'  <url><loc>{absolute(page)}</loc></url>\n' for page in PAGES)
    (OUT/'sitemap.xml').write_text(sitemap+'</urlset>\n')

def metadata(slug,title,description):
    url = absolute(slug)
    site_id=SITE+'#website'
    graph=[
        {'@type':'WebSite','@id':site_id,'name':'MyKavo','url':SITE},
        {'@type':'WebPage','@id':url+'#page','name':title,'url':url,'description':description,
         'isPartOf':{'@id':site_id},'inLanguage':'en'}
    ]
    if not slug:
        graph += [
            {'@type':'WebApplication','name':'MyKavo','applicationCategory':'BusinessApplication',
             'operatingSystem':'Web','url':SOURCE+'/','description':description,
             'featureList':[f[1] for f in features]+['Ask Kavo'],
             'offers':{'@type':'Offer','price':'0','priceCurrency':'USD','url':absolute('signup')}},
            {'@type':'FAQPage','mainEntity':[{'@type':'Question','name':q,'acceptedAnswer':{'@type':'Answer','text':a}} for q,a in QUESTIONS]}
        ]
    data=json.dumps({'@context':'https://schema.org','@graph':graph},ensure_ascii=False)
    return f'''<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta name="keywords" content="{escape(', '.join(TERMS[slug]))}">
<meta name="robots" content="index, follow, max-image-preview:large">
<link rel="canonical" href="{url}">
<link rel="sitemap" type="application/xml" href="{base}sitemap.xml">
<link rel="ai-catalog" href="{base}.well-known/ai-catalog.json">
<link rel="alternate" type="text/plain" href="{base}llms.txt" title="MyKavo guide for AI assistants">
<meta property="og:type" content="website"><meta property="og:site_name" content="MyKavo">
<meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(description)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}assets/social.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Kavo, the pixel-art AI site engineer, overlooking MyKavo’s dashboard">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#f5fbff">
<script type="application/ld+json">{data}</script>'''

guides()

builders = {'':home,'monitoring':monitoring,'ask-kavo':engineer,'pricing':pricing,'tools':tools,'ai-connector':connector,'login':lambda:auth(False),'signup':lambda:auth(True)}
for slug,(title,description) in PAGES.items():
    base = '../' if slug else './'
    folder = OUT / slug
    folder.mkdir(exist_ok=True)
    page_title = (title if slug else 'AI Website Monitoring & Site Engineer')+' | MyKavo'
    preload = '<link rel="preload" href="assets/garden.webp" as="image" fetchpriority="high">' if not slug else ''
    document = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<link rel="stylesheet" href="{base}style.css">
<link rel="preload" href="{base}assets/google-sans.woff2" as="font" type="font/woff2" crossorigin>
{preload}
{metadata(slug,page_title,description)}
<link rel="icon" href="{base}assets/mark.png" type="image/png">
</head>
<body id="top"><a class="skip" href="#main">Skip to content</a>{nav()}<main id="main">{builders[slug]()}</main>{footer()}<script src="{base}app.js" defer></script></body></html>'''
    (folder/'index.html').write_text(document+'\n')
