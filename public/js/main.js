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
    document.querySelectorAll('.lang button').forEach(function (b) {
      b.classList.toggle('active', b.getAttribute('data-lang') === lang);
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
