(function () {
  var dict = window.I18N || {};
  var supported = ['de', 'en', 'uk', 'ru'];

  function pickLang() {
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
    if (t['meta.title']) document.title = t['meta.title'];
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
    document.querySelectorAll('.lang button').forEach(function (b) {
      var on = b.getAttribute('data-lang') === lang;
      b.classList.toggle('active', on);
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
    });
    var f = document.getElementById('f-lang');
    if (f) f.value = lang;
  }

  document.querySelectorAll('.lang button').forEach(function (b) {
    b.addEventListener('click', function () {
      var l = b.getAttribute('data-lang');
      try { localStorage.setItem('zs-lang-chosen', l); } catch (e) {}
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
    ['.hero .cta', '#anfrage', '.foot'].forEach(function (sel) {
      var el = document.querySelector(sel);
      if (el) io2.observe(el);
    });
  }
})();
