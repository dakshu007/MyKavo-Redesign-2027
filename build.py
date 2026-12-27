"""Build the eight static pages for GitHub Pages, with project-relative URLs."""
from pathlib import Path
from html import escape
from random import Random
import art

OUT = Path(__file__).parent / 'docs'
SOURCE = 'https://mykavo.app'
PAGES = {
    '': ('Home', 'Monitor your website’s uptime, speed, SEO and security with MyKavo. Get help fixing issues from Kavo, your AI site engineer.'),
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
    return f'<a href="{link("")}" class="brand" aria-label="MyKavo home"><img src="{base}assets/logo.svg" width="36" height="34" alt="">MyKavo</a>'

def nav():
    anchors = ''
    for page in NAV:
        beta = '<span class="beta">Beta</span>' if page=='ask-kavo' else ''
        attrs = 'aria-current="page"' if page==slug else ''
        anchors += f'<a href="{link(page)}" {attrs}>{PAGES[page][0]}{beta}</a>'
    return f'''<header><div class="wrap header-inner">{logo()}
      <nav id="navigation">{anchors}<a class="mobile-login" href="{link('login')}">Log in</a></nav>
      <div class="actions"><a class="login" href="{link('login')}">Log in</a>
      {button('Start free',link('signup'),'arrow-up-right')}
      <button class="menu" aria-controls="navigation" aria-expanded="false" aria-label="Toggle menu">{icon('menu')}{icon('x')}</button></div></div></header>'''

def footer():
    links = ''.join(f'<a href="{link(p)}">{PAGES[p][0]}</a>' for p in NAV+['login','signup'])
    return f'''<footer><div class="wrap foot">{logo()}<nav aria-label="Footer">{links}</nav></div>
      <div class="wrap bottom"><span>© MyKavo</span><a href="#top">Back to top ↑</a></div></footer>'''

def sky():
    r = Random(47)
    dots = ''
    for i in range(104):
        x,y=r.randrange(1,100),r.randrange(1,89)
        if 4<x<51 and 8<y<80: continue
        dots+=f'<i style="left:{x}%;top:{y}%;opacity:.{r.randint(2,8)};animation-delay:-{i%9}s"></i>'
    return f'<div class="sky" aria-hidden="true">{dots}<b class="moon"></b><b class="cloud c1"></b><b class="cloud c2"></b><b class="cloud c3"></b><b class="burst b1"></b><b class="burst b2"></b><b class="burst b3"></b><b class="star s1"></b><b class="star s2"></b><b class="star s3"></b><b class="star s4"></b><b class="star s5"></b></div>'

def scene():
    return f'''<div class="scene">
       <div class="rooftop" aria-hidden="true"><svg viewBox="0 0 32 10"><path d="M0 5H7V3H9V5H12V8H14V5H15V1H17V5H18V9H20V5H23V3H25V5H32" /></svg></div>
       <button class="mascot" aria-label="Say hello to Kavo"><span class="speech" aria-live="polite">Hi, I'm Kavo!</span>
       {'<svg viewBox="0 0 28 32" shape-rendering="crispEdges" aria-hidden="true">'+art.kavo()+'</svg>'}</button>
       <img alt="" src="{base}assets/laptop.svg" class="laptop">
       </div>'''

def eyebrow(text):
    return f'<span class="eyebrow">{text}</span>'

def headline(title, description='', label=''):
    return f'''<section class="intro">{sky()}<div class="wrap">{eyebrow(label) if label else ''}
      <h1>{title}</h1><p>{description}</p></div></section>'''

def cta():
    return f'''<section class="cta">{sky()}<div class="wrap"><img alt="" src="{base}assets/kavo.svg" width="84" height="96">
       <h2>Put Kavo <em>on watch.</em></h2>{button('Start free',link('signup'))}</div></section>'''

features=[
    ('activity','Uptime','Know when your site stops responding and when it comes back online.','Availability','99.98%','Check whether the outage affects just one page or the whole site. Compare the first failure with your deployment history.'),
    ('gauge','Performance','See when pages slow down and find what’s making visitors wait.','Page load time','1.4 s','Compare how long the server takes to respond with how long it takes to load images and scripts. Start with the slowest resource.'),
    ('search','SEO','Spot missing titles, broken links, and pages search engines can’t reach.','Missing titles','3 pages','Review the affected URLs. Give each page a title that describes its content and check that the rendered HTML includes it.'),
    ('shield-check','Security','Find weak spots in your site’s security settings and learn how to close them.','HTTPS redirect','Active','Check that the HTTP version of each page redirects to its HTTPS equivalent and that all page resources use HTTPS.'),
    ('lock-keyhole','SSL certificates','Keep an eye on certificate expiry dates to avoid browser warnings.','Certificate expires in','46 days','Check your hosting provider’s renewal settings and verify that the certificate covers both your root domain and www.'),
    ('globe','Domains','Stay ahead of domain renewals and catch changes that can take your site offline.','Domain expires in','178 days','Confirm auto-renewal is enabled with your registrar, check the billing method and verify the renewal contact.'),
]

def cards():
    items = ''.join(f'''<a class="card" href="{link('monitoring')}#{item[0]}"><div class="card-top"><span class="tile">{icon(item[0])}</span>{icon('arrow-up-right')}</div><h3>{item[1]}</h3><p>{item[2]}</p></a>''' for item in features)
    return f'''<section class="wrap section center" id="categories">{eyebrow('Monitoring')}<h2>One dashboard. <em>Every vital sign.</em></h2><div class="cards">{items}</div></section>'''

prompts=[
  ('Why is my homepage slow?', 'The main image takes 3.2 seconds to load.', 'It’s a 3 MB PNG displayed at just 800 pixels wide. Export a WebP at the size you need, add responsive variants, and avoid lazy-loading this image above the fold. Then measure the page again.'),
  ('Why did my site go down?', 'Your server returned a 502 after the latest deploy.', 'The gateway could not get a valid response from your app. Check the app logs at the time of the deploy, confirm the service started, and verify the port your proxy uses.'),
  ('How can I improve my SEO?', 'Three product pages have the same title.', 'Write a unique title for each product using its name and most useful differentiator. Update the page template, then check the titles in the rendered HTML.'),
]

def chat():
    choices=''.join(f'<button class="prompt" aria-pressed="{str(i==0).lower()}">{p[0]}</button>' for i,p in enumerate(prompts))
    answers=''.join(f'<div class="answer" {"" if i==0 else "hidden"}><b>{p[1]}</b><p>{p[2]}</p></div>' for i,p in enumerate(prompts))
    return f'''<article class="chat panel"><div class="panel-heading"><img src="{base}assets/logo.svg" alt="" width="26" height="24">Ask Kavo<span>Example</span></div>
      <div class="prompts">{choices}</div><div aria-live="polite">{answers}</div></article>'''

def demo():
    slides=[
       ('globe','Add your website','Start with your URL. MyKavo watches your site and keeps the results together in your dashboard.','example.com','Monitoring active'),
       ('gauge','Spot a slowdown','See which check changed, when it happened, and which page needs attention.','Homepage load time','1.4 s → 4.6 s'),
       ('messages-square','Ask Kavo for a fix','Kavo uses your site’s results to explain the problem and suggest the next step.','Kavo suggests','Resize the 3 MB hero image.'),
    ]
    body=''.join(f'''<div class="slide" {"" if i==0 else "hidden"}><span class="eyebrow">Demo · 0{i+1} / 03</span><h3>{s[1]}</h3><p>{s[2]}</p><div class="result">{icon(s[0])}<div><small>{s[3]}</small><b>{s[4]}</b></div></div></div>''' for i,s in enumerate(slides))
    return f'''<dialog aria-label="How MyKavo works"><button aria-label="Close demo" class="close">{icon('x')}</button>
     <div aria-live="polite">{body}</div>
     <div class="row"><button class="back" disabled>{icon('arrow-left')} Back</button>
     <button class="next button">Next {icon('arrow-right')}</button>{button('Start free',link('signup'))}</div></dialog>'''

def home():
    return f'''<section class="hero">{sky()}<div class="city" aria-hidden="true"></div>
     <div class="wrap hero-inner"><div class="copy">
     <div class="status"><span></span>24/7 website monitoring</div>
     <h1>Your website,<br><em>in good hands.</em></h1>
     <p>MyKavo monitors your uptime, speed, SEO, and security. Kavo, your AI site engineer, helps you fix issues before they cost you.</p>
     <div class="row">{button('Start free',link('signup'))}<button class="button secondary" id="demo">{icon('circle-play')}See how it works</button></div>
     <div class="reassure">{icon('check')} Free to start. Upgrade anytime.</div>
     </div>{scene()}</div></section>
     {cards()}
     <section class="band"><div class="wrap section split"><div>{eyebrow('Site Engineer · Beta')}<h2>Ask Kavo.<br><em>Get a fix.</em></h2><p>Turn a warning into a plan. Ask a question about your site and get an explanation you can act on.</p>{button('Meet your site engineer',link('ask-kavo'))}</div>{chat()}</div></section>
     <section class="wrap section center">{eyebrow('Explore MyKavo')}<h2>More ways to <em>work with Kavo.</em></h2>
     <div class="pair"><a class="card" href="{link('tools')}">{icon('wrench')}<h3>Free website tools {icon('arrow-up-right')}</h3><p>Preview search results, create campaign links, and write crawl rules in your browser.</p></a>
     <a class="card" href="{link('ai-connector')}">{icon('messages-square')}<h3>Claude & ChatGPT {icon('arrow-up-right')}</h3><p>Bring your site’s monitoring data into the AI chat you already use.</p></a></div></section>
     {cta()}{demo()}'''

def monitoring():
    choices,panels='',''
    for i,(symbol,name,desc,metric,score,action) in enumerate(features):
        choices+=f'<button aria-pressed="{str(not i).lower()}" data-id="{symbol}">{icon(symbol)}{name}</button>'
        panels+=f'''<div class="monitor-panel panel" {"" if i==0 else "hidden"}><div class="panel-heading">{icon(symbol)}{name}<span>Example report</span></div>
        <p>{desc}</p><div class="result"><div><small>{metric}</small><strong>{score}</strong></div>{icon(symbol)}</div>
        <h3>What to check</h3><p>{action}</p></div>'''
    return headline('Website <em>monitoring.</em>', 'Explore the checks that keep your website healthy. Choose a category to see an example report.', 'On watch 24/7')+f'''<section class="wrap explorer tabs"><div class="choices">{choices}</div><div aria-live="polite" class="panels">{panels}</div></section>'''+cta()

def engineer():
    return headline('Meet your <em>site engineer.</em>', 'Ask Kavo about your website in plain language. Try an example below to see how Kavo turns a finding into a fix.', 'Ask Kavo · Beta')+f'''<section class="wrap split engineer"><div class="portrait"><img src="{base}assets/kavo.svg" alt="Kavo wearing a little orange and white hat"><img src="{base}assets/laptop.svg" alt=""></div>{chat()}</section>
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
    return f'''<section class="auth">{sky()}<div class="city"></div><div class="panel"><img src="{base}assets/kavo.svg" width="70" height="80" alt="Kavo">
       <h1>{heading}</h1><p>{desc}</p>{button(label,SOURCE+route,'arrow-up-right')}
       <small>{icon("lock-keyhole")} Secure sign-in on mykavo.app</small><div class="toggle">{toggle}</div></div></section>'''

builders = {'':home,'monitoring':monitoring,'ask-kavo':engineer,'pricing':pricing,'tools':tools,'ai-connector':connector,'login':lambda:auth(False),'signup':lambda:auth(True)}
for slug,(title,description) in PAGES.items():
    base = '../' if slug else './'
    folder = OUT / slug
    folder.mkdir(exist_ok=True)
    document = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title) if slug else 'Website monitoring & AI site engineer'} | MyKavo</title>
<meta name="description" content="{escape(description)}"><meta name="theme-color" content="#131313">
<link rel="icon" href="{base}assets/logo.svg" type="image/svg+xml">
<link rel="preload" href="{base}assets/outfit.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{base}style.css"><script src="{base}app.js" defer></script></head>
<body id="top"><a class="skip" href="#main">Skip to content</a>{nav()}<main id="main">{builders[slug]()}</main>{footer()}</body></html>'''
    (folder/'index.html').write_text(document+'\n')
