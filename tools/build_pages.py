# -*- coding: utf-8 -*-
"""Builds the static per-language landing pages into ../public/<lang>/.
Run: node dump_i18n.js && python3 build_pages.py"""
import json, re, os, html
from content import L, UI, PAGES, ASIA, NAV
HERE=os.path.dirname(os.path.abspath(__file__)); PUB=os.path.join(HERE,'..','public')
I18N=json.load(open(os.path.join(HERE,'i18n.json'),encoding='utf-8'))
BASE='https://zurichstay.ch'
src=open(os.path.join(PUB,'flughafen-kloten.html'),encoding='utf-8').read()
sprite=src[src.index('<svg xmlns'):src.index('<header class="top">')]
header=src[src.index('<header class="top">'):src.index('<main id="top">')]
footer=src[src.index('<footer class="foot">'):src.index('<script src="js/i18n.js">')]
HREFLANG={'en':'en','de':'de','uk':'uk','ru':'ru','ja':'ja','zh':'zh-Hans'}
for _l in ASIA: I18N[_l]=NAV[_l]
def langs(key): return [x for x in L+ASIA if x in PAGES[key]['slug']]
def q(l): return l if l in L else 'en'   # language for links into the JS-switched pages
LBL={'ja':('JA','日本語'),'zh':('ZH','中文')}
def url(key,l):
    s=PAGES[key]['slug'][l]
    return '/flughafen-kloten' if s is None else '/%s/%s'%(l,s)
def localize(chunk,l):
    d=I18N[l]
    chunk=re.sub(r'(data-i18n="([^"]+)">)([^<]*)(<)',lambda m:m.group(1)+html.escape(d.get(m.group(2),m.group(3)),quote=False)+m.group(4),chunk)
    chunk=re.sub(r'(href|src)="(?!https?:|/|#|mailto:|tel:)([^"]+)"',r'\1="/\2"',chunk)   # root-relative assets
    chunk=re.sub(r'href="/(#[a-z]+)?"',lambda m:'href="/?lang=%s%s"'%(q(l),m.group(1) or ''),chunk)
    chunk=re.sub(r'href="/(apartments|car-rental|services|transfer|firmen|ueber-uns|oerlikon|flughafen-kloten)"',r'href="/\1?lang=%s"'%q(l),chunk)
    return chunk
def e(t): return html.escape(t,quote=False)
def page(key,l):
    P=PAGES[key]; T=P[l]; U=dict(UI[l])
    if key=='family':   # families: van for up to 6
        for x,y in [('up to 4 guests','up to 6 guests'),('bis 4 Personen','bis 6 Personen'),('до 4 осіб','до 6 осіб'),('до 4 человек','до 6 человек')]: U['promo_n']=U['promo_n'].replace(x,y)
    pass; canon=BASE+url(key,l)
    alts=''.join('<link rel="alternate" hreflang="%s" href="%s%s">\n'%(HREFLANG[x],BASE,url(key,x)) for x in langs(key))
    alts+='<link rel="alternate" hreflang="x-default" href="%s%s">\n'%(BASE,url(key,'en'))
    hd=localize(header,l)
    extra=''.join('<button type="button" data-lang="%s" aria-label="%s">%s</button>'%(x,LBL[x][1],LBL[x][0]) for x in langs(key) if x in ASIA)
    hd=hd.replace('aria-label="Русский">RU</button>','aria-label="Русский">RU</button>'+extra)
    if len(langs(key))==1: hd=re.sub(r'<nav class="lang".*?</nav>','',hd,flags=re.S)   # single-language page: no switcher
    for x in langs(key):   # language buttons lead to the sibling page
        hd=hd.replace('data-lang="%s"'%x,'data-lang="%s" data-href="%s"'%(x,url(key,x)+('?lang=de' if PAGES[key]['slug'][x] is None else '')))
    cta='/?lang=%s%s#anfrage'%(q(l),('&gegend='+P['gegend'].replace(' ','%20')) if P['gegend'] else '')
    hd=hd.replace('href="/?lang=%s#anfrage"'%q(l),'href="%s"'%cta)
    ft=localize(footer,l).replace('href="/?lang=%s#anfrage"'%q(l),'href="%s"'%cta)
    faq_ld=json.dumps({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in T['faq']]},ensure_ascii=False)
    ll=l if l in L else 'en'
    others=[k for k in PAGES if k!=key and ll in PAGES[k]['slug']]
    note=('        <p class="lp-note">%s</p>\n'%e(T['note'])) if T.get('note') else ''
    path=''
    if T.get('path'):
        PT=T['path']
        steps=''.join('        <li class="reveal"><span class="path-when">%s</span><h3>%s</h3><p>%s</p></li>\n'%(e(w),e(h),e(t)) for w,h,t in PT['steps'])
        path='''  <section class="section navy path-sec">
    <div class="wrap">
      <div class="head center reveal"><p class="eyebrow">%s</p><h2>%s</h2><p class="path-lead">%s</p></div>
      <ol class="path">
%s      </ol>
      <p class="path-note reveal">%s</p>
    </div>
  </section>

'''%(e(PT['eyebrow']),e(PT['h']),e(PT['lead']),steps,e(PT['note']))
    asia='<script src="/js/asia-i18n.js"></script>\n' if l in ASIA else ''
    links=''.join('<li><a href="%s">%s</a></li>'%(url(k,ll)+('?lang=de' if PAGES[k]['slug'][ll] is None else ''),e((PAGES[k][ll]['h1'] if ll in PAGES[k] else 'Möblierte Apartments am Flughafen Zürich'))) for k in others)
    return f'''<!DOCTYPE html>
<html lang="{HREFLANG[l]}" data-fixed-lang="{l}">
<head>
<meta charset="utf-8">
<!-- Google tag -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-NDZS9PJ8"></script>
<script async src="https://www.googletagmanager.com/gtag/js?id=AW-18621150366"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'AW-18621150366');
</script>

<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(T['title'])}</title>
<meta name="description" content="{html.escape(T['desc'])}">
<link rel="canonical" href="{canon}">
{alts}<meta property="og:title" content="{html.escape(T['title'])}">
<meta property="og:description" content="{html.escape(T['desc'])}">
<meta property="og:type" content="website">
<meta property="og:url" content="{canon}">
<meta property="og:site_name" content="ZurichStay">
<meta property="og:image" content="https://zurichstay.ch/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<script>document.documentElement.className='js'</script>
<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="icon" href="/favicon-96.png" type="image/png" sizes="96x96"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#14213d">
<link rel="preload" href="/fonts/playfair-display-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/manrope-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/style.css">
<script type="application/ld+json">{faq_ld}</script>
</head>
<body class="home" data-page="lp-{key}">
{localize(sprite,l) if False else sprite}{hd}
<main id="top">
  <section class="hero sub">
    <img class="hero-img" src="/img/{P['img']}" alt="" fetchpriority="high" decoding="async">
    <div class="wrap">
      <div class="hero-copy">
        <p class="eyebrow"><a href="/?lang={q(l)}#gegenden" class="back">{e(U['back'])}</a></p>
        <h1>{e(T['h1'])}</h1>
        <p class="lead">{e(T['lead'])}</p>
{note}        <p class="cta"><a class="btn btn-primary" href="{cta}">{e(U['cta'])}</a></p>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap split">
      <div class="reveal">
        <h2>{e(U['who'])}</h2>
        <ul class="facts">
{''.join('          <li><svg class="ico" aria-hidden="true"><use href="#i-check"/></svg><span>%s</span></li>'%e(x)+chr(10) for x in T['why'])}        </ul>
        <p class="lp-body">{e(T['body'])}</p>
      </div>
      <div class="reveal d1">
        <div class="promo">
          <p class="promo-tag"><svg class="ico" aria-hidden="true"><use href="#i-plane"/></svg>{e(U['promo_t'])}</p>
          <p class="promo-text">{e(U['promo'])}</p>
          <p class="promo-note">{e(U['promo_n'])}</p>
        </div>
        <div class="price">
          <h3>{e(U['price_t'])}</h3>
          <p class="price-row"><span>{e(U['p1'])}</span><strong>{e(U['p1v'])}</strong></p>
          <p class="price-row"><span>{e(U['p2'])}</span><strong>{e(U['p2v'])}</strong></p>
          <p class="note">{e(U['pnote'])}</p>
        </div>
      </div>
    </div>
  </section>

{path}  <section class="section sand">
    <div class="wrap">
      <div class="head center reveal"><h2>{e(U['faq'])}</h2></div>
      <div class="faq reveal">
{''.join('        <details><summary>%s</summary><p>%s</p></details>'%(e(q),e(a))+chr(10) for q,a in T['faq'])}      </div>
      <p class="cta center lp-cta"><a class="btn btn-primary" href="{cta}">{e(U['cta'])}</a></p>
      <h3 class="lp-more-t">{e(U['more'])}</h3>
      <ul class="lp-more">{links}</ul>
    </div>
  </section>
</main>

{ft}<script src="/js/i18n.js"></script>
<script src="/js/pages-i18n.js"></script>
<script src="/js/more-i18n.js"></script>
{asia}<script src="/js/main.js"></script>
</body>
</html>
'''
made=[]
for key in PAGES:
    for l in langs(key):
        s=PAGES[key]['slug'][l]
        if s is None: continue
        os.makedirs(os.path.join(PUB,l),exist_ok=True)
        open(os.path.join(PUB,l,s+'.html'),'w',encoding='utf-8').write(page(key,l)); made.append(url(key,l))
# sitemap
old=['/','/acasa-suites.html','/apartments','/car-rental','/services','/transfer','/cleaning','/firmen','/oerlikon','/flughafen-kloten','/ueber-uns']
sm='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
for u in old: sm+='  <url><loc>%s%s</loc></url>\n'%(BASE,u)
for key in PAGES:
    for l in langs(key):
        if PAGES[key]['slug'][l] is None: continue
        sm+='  <url><loc>%s%s</loc>'%(BASE,url(key,l))+''.join('<xhtml:link rel="alternate" hreflang="%s" href="%s%s"/>'%(x,BASE,url(key,x)) for x in langs(key))+'</url>\n'
open(os.path.join(PUB,'sitemap.xml'),'w',encoding='utf-8').write(sm+'</urlset>\n')
print(len(made),'pages');print('\n'.join(made))

open(os.path.join(PUB,'js','asia-i18n.js'),'w',encoding='utf-8').write('/* Header and footer texts for the Japanese and Chinese landing pages. */\nwindow.I18N=window.I18N||{};\n'+''.join('window.I18N.%s=%s;\n'%(l,json.dumps(NAV[l],ensure_ascii=False)) for l in ASIA))
