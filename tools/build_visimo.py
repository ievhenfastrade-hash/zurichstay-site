"""Build public/visimo-kloten.html from the acasa-suites.html shell. Facts: only those VISIMO confirmed in writing."""
import re, pathlib
P = pathlib.Path(__file__).resolve().parent.parent / "public"
s = (P / "acasa-suites.html").read_text()
s = re.sub(r"<title>.*?</title>", "<title>VISIMO Apartments Kloten – Studios mit Balkon | ZurichStay</title>", s)
s = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="VISIMO Apartments in Kloten: Studios mit Balkon, eigener Küche und privatem Badezimmer für bis zu 3 Erwachsene. Anfrage über ZurichStay, Preis auf Anfrage.">', s)
s = re.sub(r'<link rel="canonical" href="[^"]*">', '<link rel="canonical" href="https://zurichstay.ch/visimo-kloten">\n<meta property="og:title" content="VISIMO Apartments Kloten – Studios mit Balkon">\n<meta property="og:image" content="https://zurichstay.ch/img/partners/visimo/vk-studio.webp">\n<meta property="og:url" content="https://zurichstay.ch/visimo-kloten">', s)
s = s.replace("<span>Fotos: Acasa Suites</span>", "<span>Fotos: VISIMO Apartments AG</span>")
assert "VISIMO Apartments AG</span>" in s
s = s.replace('<li><a href="acasa-suites.html">Acasa Suites</a></li>', '<li><a href="acasa-suites.html">Acasa Suites</a></li>\n          <li><a href="/visimo-kloten">VISIMO Kloten</a></li>', 1)
s = s.replace("<body>", '<body class="home" data-page="visimo-kloten">', 1)
I = "img/partners/visimo/vk-"
def fig(n, k, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<figure{c}><img src="{I}{n}.webp" loading="lazy" decoding="async" alt="" data-i18n-alt="vk.a.{k}"></figure>'
mosaic = "".join([
    fig("studio", "studio", "w2 h2"), fig("schlafsofa", "sofa"), fig("doppelbett", "bett"),
    fig("essplatz", "ess"), fig("kueche", "kueche"), fig("balkon", "balkon", "w2 h2"),
    fig("bad", "bad"), fig("dusche", "dusche"), fig("eingang-bad", "eingang"), fig("studio-balkontuer", "balktuer"),
    fig("gebaeude", "haus", "w2 h2"), fig("aufenthaltsraum", "lounge", "w2"),
    fig("bibliothek", "lib"), fig("waschsalon", "wasch"),
])
ck = '<svg class="ico" aria-hidden="true"><use href="#i-check"/></svg>'
feats = "".join(f'<li>{ck}<span data-i18n="vk.f{i}"></span></li>' for i in range(1, 7))
main = f'''<main id="top">
  <section class="hero sub sm-hero">
    <img class="hero-img" src="{I}studio-balkontuer.webp" alt="" data-i18n-alt="vk.a.balktuer" fetchpriority="high" decoding="async">
    <div class="wrap">
      <div class="hero-copy">
        <p class="eyebrow" data-i18n="vk.eyebrow"></p>
        <h1 data-i18n="vk.title"></h1>
        <p class="lead" data-i18n="vk.lead"></p>
        <p class="cta"><a class="btn btn-primary" href="#buchen" data-i18n="vk.cta"></a></p>
      </div>
    </div>
  </section>
  <section class="section sand">
    <div class="wrap">
      <div class="head center reveal"><h2 data-i18n="vk.gal"></h2><p class="sm-sub" data-i18n="vk.gall"></p></div>
      <div class="sm-mosaic gal-lb reveal">{mosaic}</div>
      <p class="sm-credit" data-i18n="vk.src"></p>
    </div>
  </section>
  <section class="section paper">
    <div class="wrap">
      <div class="head reveal"><h2 data-i18n="vk.inc"></h2></div>
      <ul class="feat reveal">{feats}</ul>
      <p class="price-ask reveal"><svg class="ico" aria-hidden="true"><use href="#i-tag"/></svg><span data-i18n="vk.price"></span></p>
    </div>
  </section>
  <section class="section dark" id="buchen">
    <div class="wrap request">
      <div class="request-side reveal">
        <p class="eyebrow" data-i18n="vk.bk.eyebrow"></p>
        <h2 data-i18n="vk.bk.title"></h2>
        <p class="sub" data-i18n="vk.bk.lead"></p>
        <ul class="ticks">
          <li>{ck}<span data-i18n="hero.b1"></span></li>
        </ul>
      </div>
      <form class="form reveal d1" id="buchung" data-operator="visimo" name="buchung" method="POST" action="/danke.html" data-netlify="true" netlify-honeypot="website">
        <input type="hidden" name="form-name" value="buchung">
        <input type="hidden" name="anbieter" value="VISIMO Apartments Kloten">
        <input type="hidden" name="sprache" id="f-lang" value="de">
        <p class="hp"><label>Website <input name="website" tabindex="-1" autocomplete="off"></label></p>
        <label><span data-i18n="vk.bk.cat"></span>
          <select name="kategorie"><option value="visimo-studio" data-i18n="vk.bk.opt" selected></option></select></label>
        <div class="grid">
          <label><span data-i18n="form.from"></span><input type="date" name="anreise" required></label>
          <label><span data-i18n="form.to"></span><input type="date" name="abreise" required></label>
        </div>
        <p class="b-status" id="b-status" hidden aria-live="polite"></p>
        <div class="grid">
          <label><span data-i18n="form.name"></span><input name="name" required autocomplete="name"></label>
          <label><span data-i18n="form.email"></span><input type="email" name="email" required autocomplete="email"></label>
          <label><span data-i18n="form.phone"></span><input type="tel" name="telefon" autocomplete="tel"></label>
          <label><span data-i18n="form.persons"></span><input type="number" name="personen" min="1" max="4" value="1" inputmode="numeric"></label>
        </div>
        <label><span data-i18n="form.msg"></span><textarea name="nachricht" rows="3"></textarea></label>
        <label class="consent"><input type="checkbox" name="einwilligung" required> <span data-i18n-html="form.consent"></span></label>
        <button class="btn btn-primary btn-block" type="submit" data-i18n="vk.bk.send"></button>
        <p class="note" style="margin-top:12px" data-i18n="vk.bk.note"></p>
      </form>
    </div>
  </section>
  <section class="section">
    <div class="wrap">
      <div class="head reveal"><h2 data-i18n="vk.how"></h2></div>
      <ol class="steps">
        <li class="reveal"><span class="badge"><svg class="ico" aria-hidden="true"><use href="#i-send"/></svg></span><p data-i18n="vk.h1"></p></li>
        <li class="reveal"><span class="badge"><svg class="ico" aria-hidden="true"><use href="#i-list"/></svg></span><p data-i18n="vk.h2"></p></li>
        <li class="reveal"><span class="badge"><svg class="ico" aria-hidden="true"><use href="#i-key"/></svg></span><p data-i18n="vk.h3"></p></li>
      </ol>
      <p class="after reveal"><a class="btn btn-primary" href="#buchen" data-i18n="vk.cta"></a></p>
      <p class="after reveal"><a href="/apartments" data-i18n="nav.apts"></a> · <a href="/" data-i18n="vk.back"></a></p>
    </div>
  </section>
</main>'''
s = re.sub(r"<main id=\"top\">.*?</main>", lambda m: main, s, flags=re.S)
s = s.replace('<script src="js/acasa-i18n.js"></script>', '<script src="js/acasa-i18n.js"></script>\n<script src="js/visimo-i18n.js"></script>')
s = s.replace('<script src="js/acasa-units-i18n.js"></script>\n', '')
s = s.replace('<script src="js/booking.js"></script>', '<script src="js/booking.js"></script>\n<script src="js/gallery.js"></script>')
(P / "visimo-kloten.html").write_text(s)
print("ok", len(s))
