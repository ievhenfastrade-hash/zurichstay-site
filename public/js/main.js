(function () {
  var dict = window.I18N || {};
  var supported = ['de', 'en', 'uk', 'ru'];

  // Static landing pages (/en/..., /de/...) carry their language in the markup.
  var fixed = document.documentElement.getAttribute('data-fixed-lang');

  function pickLang() {
    if (fixed && dict[fixed]) return fixed;
    var q = new URLSearchParams(location.search).get('lang');
    if (q && supported.indexOf(q) > -1) return q;
    try {
      var s = localStorage.getItem('zs-lang-chosen');
      if (s && supported.indexOf(s) > -1) return s;
    } catch (e) {}
    // German browsers get German; everyone else starts in English
    // (UA/RU visitors can switch with the language buttons).
    var n = (navigator.language || 'en').slice(0, 2).toLowerCase();
    return n === 'de' ? 'de' : 'en';
  }

  function apply(lang) {
    var t = dict[lang] || dict.de;
    document.documentElement.lang = lang;
    if (t['meta.title'] && !fixed) document.title = t['meta.title'];
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var v = t[el.getAttribute('data-i18n')];
      if (v != null) el.textContent = v;
    });
    document.querySelectorAll('[data-i18n-html]').forEach(function (el) {
      var v = t[el.getAttribute('data-i18n-html')];
      if (v != null) el.innerHTML = v;
    });
    document.querySelectorAll('[data-i18n-ph]').forEach(function (el) {
      var v = t[el.getAttribute('data-i18n-ph')];
      if (v != null) el.setAttribute('placeholder', v);
    });
    document.querySelectorAll('[data-i18n-alt]').forEach(function (el) {
      var v = t[el.getAttribute('data-i18n-alt')];
      if (v != null) el.setAttribute('alt', v);
    });
    document.querySelectorAll('.lang button[data-lang]').forEach(function (b) {
      var on = b.getAttribute('data-lang') === lang;
      b.classList.toggle('active', on);
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    var f = document.getElementById('f-lang');
    if (f) f.value = lang;
    var tg = document.querySelector('.lang-toggle span');
    if (tg) tg.textContent = lang === 'uk' ? 'UA' : lang.toUpperCase();
  }

  // Language switcher as a dropdown: one globe button, the languages open below it.
  var NAMES = { de: 'Deutsch', en: 'English', uk: 'Українська', ru: 'Русский', ja: '日本語', zh: '中文' };
  var langNav = document.querySelector('.lang');
  if (langNav) {
    var menu = document.createElement('div');
    menu.className = 'lang-menu';
    Array.prototype.slice.call(langNav.querySelectorAll('button[data-lang]')).forEach(function (b) {
      b.textContent = NAMES[b.getAttribute('data-lang')] || b.textContent;
      menu.appendChild(b);
    });
    var toggle = document.createElement('button');
    toggle.type = 'button';
    toggle.className = 'lang-toggle';
    toggle.setAttribute('aria-haspopup', 'true');
    toggle.setAttribute('aria-expanded', 'false');
    toggle.setAttribute('aria-label', 'Language');
    toggle.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3a14 14 0 0 1 0 18a14 14 0 0 1 0-18"/></svg><span></span><svg class="chev" viewBox="0 0 24 24" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>';
    langNav.appendChild(toggle);
    langNav.appendChild(menu);
    langNav.classList.add('lang-dd');
    var setOpen = function (on) {
      langNav.classList.toggle('open', on);
      toggle.setAttribute('aria-expanded', on ? 'true' : 'false');
    };
    toggle.addEventListener('click', function (e) { e.stopPropagation(); setOpen(!langNav.classList.contains('open')); });
    menu.addEventListener('click', function () { setOpen(false); });
    document.addEventListener('click', function (e) { if (!langNav.contains(e.target)) setOpen(false); });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape') setOpen(false); });
  }

  document.querySelectorAll('.lang button[data-lang]').forEach(function (b) {
    b.addEventListener('click', function () {
      var l = b.getAttribute('data-lang');
      try { localStorage.setItem('zs-lang-chosen', l); } catch (e) {}
      var href = b.getAttribute('data-href');
      if (href) { location.href = href; return; }
      apply(l);
    });
  });

  apply(pickLang());
})();

/* UI polish: header state, reveal on scroll, mobile CTA bar */
(function () {
  var top = document.querySelector('.top');
  if (top) {
    var onScroll = function () { top.classList.toggle('scrolled', window.scrollY > 24); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }

  var items = document.querySelectorAll('.reveal');
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (!('IntersectionObserver' in window) || reduce) {
    items.forEach(function (el) { el.classList.add('in'); });
  } else {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    items.forEach(function (el) { io.observe(el); });
  }

  // Hide the sticky bar while the hero buttons, the request form or the footer are on screen.
  var bar = document.getElementById('bar');
  if (bar && 'IntersectionObserver' in window) {
    var visible = new Set();
    var io2 = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { e.isIntersecting ? visible.add(e.target) : visible.delete(e.target); });
      bar.classList.toggle('hide', visible.size > 0);
    }, { threshold: 0.05 });
    ['.hero .cta', '.qbar', '.page-cta', '#anfrage', '.foot'].forEach(function (sel) {
      var el = document.querySelector(sel);
      if (el) io2.observe(el);
    });
  }
})();

/* Navigation (mobile menu, current page), quick request bar and form prefill */
(function () {
  var top = document.querySelector('.top');
  var btn = document.querySelector('.menu-btn');
  if (top && btn) {
    btn.addEventListener('click', function () {
      var open = !top.classList.contains('open');
      top.classList.toggle('open', open);
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.querySelectorAll('.nav a').forEach(function (a) {
      a.addEventListener('click', function () { top.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); });
    });
  }
  var path = location.pathname.replace(/\.html$/, '').replace(/\/$/, '') || '/';
  document.querySelectorAll('.nav a').forEach(function (a) {
    if (a.getAttribute('href') === path) a.setAttribute('aria-current', 'page');
  });

  var form = document.querySelector('form[name="anfrage"]');
  function fill(src) {
    if (!form) return false;
    var any = false;
    ['anreise', 'abreise', 'personen', 'gegend'].forEach(function (k) {
      var v = src[k];
      if (v && form.elements[k]) { form.elements[k].value = v; any = true; }
    });
    var s = src.s;
    var dict = (window.I18N || {})[document.documentElement.lang || 'de'] || {};
    if (s && dict['pre.' + s] && form.elements.nachricht && !form.elements.nachricht.value) {
      form.elements.nachricht.value = dict['pre.' + s]; any = true;
    }
    return any;
  }
  // Values passed in the address (from the quick bar or a service link on another page)
  var p = new URLSearchParams(location.search), src = {};
  p.forEach(function (v, k) { src[k] = v; });
  if (fill(src) && location.hash !== '#anfrage') {
    var t = document.getElementById('anfrage'); if (t) t.scrollIntoView();
  }

  if (form && form.elements.anreise && form.elements.abreise) {
    var fa = form.elements.anreise, fb = form.elements.abreise;
    fa.addEventListener('change', function () {
      fb.min = nextDay(fa.value); if (fb.value && fb.value <= fa.value) fb.value = '';
    });
  }
  // Quick bar: dates and guests go straight to WhatsApp with a ready-made message
  // Where did the visitor come from? Kept for this browser session and sent with every request.
  function zsSource() {
    var saved = null;
    try { saved = sessionStorage.getItem('zs-src'); } catch (e) {}
    if (saved) return saved;
    var p = new URLSearchParams(location.search), parts = [];
    if (p.get('gclid') || p.get('gbraid') || p.get('wbraid')) parts.push('Google Ads');
    if (p.get('fbclid')) parts.push('Facebook/Instagram');
    ['utm_source', 'utm_medium', 'utm_campaign'].forEach(function (k) { if (p.get(k)) parts.push(k.slice(4) + '=' + p.get(k)); });
    if (!parts.length) {
      var r = '';
      try { r = document.referrer ? new URL(document.referrer).hostname : ''; } catch (e) {}
      parts.push(r && r.indexOf('zurichstay') === -1 ? 'Referrer: ' + r : 'direkt / unbekannt');
    }
    var v = 'Quelle: ' + parts.join(', ') + ' | Einstieg: ' + location.pathname;
    try { sessionStorage.setItem('zs-src', v); } catch (e) {}
    return v;
  }
  var ZS_SRC = zsSource();
  document.querySelectorAll('.f-src').forEach(function (i) { i.value = ZS_SRC + ' | Formular: ' + location.pathname; });

  var WA_NUMBER = '41798850239';
  var WA_TEXT = {
    de: ['Hallo ZurichStay, ich möchte ein Apartment in Zürich reservieren', 'vom {a} bis {b}', 'ab {a}', '{n} Person(en)'],
    en: ['Hello ZurichStay, I would like to book an apartment in Zurich', 'from {a} to {b}', 'from {a}', '{n} guest(s)'],
    uk: ['Вітаю, ZurichStay! Я хочу забронювати апартаменти в Цюриху', 'з {a} по {b}', 'з {a}', 'гостей: {n}'],
    ru: ['Здравствуйте, ZurichStay! Я хочу забронировать апартаменты в Цюрихе', 'с {a} по {b}', 'с {a}', 'гостей: {n}']
  };
  function dmy(v) { var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(v || ''); return m ? m[3] + '.' + m[2] + '.' + m[1] : ''; }
  function nextDay(v) { if (!v) return ''; var d = new Date(v + 'T12:00:00'); d.setDate(d.getDate() + 1); return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0'); }
  function localToday() { var d = new Date(); d.setMinutes(d.getMinutes() - d.getTimezoneOffset()); return d.toISOString().slice(0, 10); }
  document.querySelectorAll('.qbar').forEach(function (q) {
    var today = localToday();
    var from = q.elements.anreise, to = q.elements.abreise;
    q.querySelectorAll('input[type="date"]').forEach(function (i) { i.min = today; });
    if (from && to) from.addEventListener('change', function () {
      to.min = nextDay(from.value) || today;
      if (to.value && to.value <= from.value) to.value = '';
    });
    var ppl = q.elements.personen;
    if (ppl) {
      var steps = q.querySelectorAll('.step');
      var sync = function () {
        var v = Math.min(10, Math.max(1, parseInt(ppl.value, 10) || 1)); ppl.value = v;
        steps.forEach(function (s) { s.disabled = (s.dataset.step < 0 && v <= 1) || (s.dataset.step > 0 && v >= 10); });
      };
      steps.forEach(function (s) { s.addEventListener('click', function () { ppl.value = (parseInt(ppl.value, 10) || 1) + Number(s.dataset.step); sync(); }); });
      ppl.addEventListener('change', sync); sync();
    }
    q.addEventListener('submit', function (e) {
      e.preventDefault();
      var t = WA_TEXT[document.documentElement.lang] || WA_TEXT.de;
      var a = dmy(from && from.value), b = dmy(to && to.value);
      var n = Math.max(1, parseInt(q.elements.personen && q.elements.personen.value, 10) || 1);
      var parts = [t[0] + ':', (b ? t[1] : t[2]).replace('{a}', a).replace('{b}', b) + ',', t[3].replace('{n}', n) + '.'];
      var url = 'https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(parts.join(' '));
      if (typeof window.gtag === 'function') window.gtag('event', 'whatsapp_quick_request', { persons: n });
      try { (window.dataLayer = window.dataLayer || []).push({ event: 'whatsapp_quick_request', persons: n }); } catch (e) {}
      // Keep a copy of the request: WhatsApp itself leaves no trace on the site.
      try {
        var body = new URLSearchParams({
          'form-name': 'whatsapp',
          anreise: (from && from.value) || '',
          abreise: (to && to.value) || '',
          personen: String(n),
          sprache: document.documentElement.lang || '',
          nachricht: 'WhatsApp-Schnellanfrage – Gast schreibt per WhatsApp (+41 79 885 02 39)',
          quelle: ZS_SRC + ' | Formular: ' + location.pathname
        });
        fetch('/', { method: 'POST', headers: { 'Content-Type': 'application/x-www-form-urlencoded' }, body: body.toString(), keepalive: true }).catch(function () {});
      } catch (e) {}
      var w = window.open(url, '_blank', 'noopener');
      if (!w) location.href = url;
    });
  });
})();

// Phone clicks: tel: links -> GA4 event "phone_call_click" (key event in GA4).
(function () {
  document.addEventListener('click', function (e) {
    var a = e.target && e.target.closest && e.target.closest('a[href^="tel:"]');
    if (!a) return;
    var num = a.getAttribute('href').slice(4);
    if (typeof window.gtag === 'function') window.gtag('event', 'phone_call_click', { phone_number: num, page_path: location.pathname });
  }, true);
})();
