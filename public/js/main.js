(function () {
  var dict = window.I18N || {};
  var supported = ['de', 'en', 'uk', 'ru'];

  function pickLang() {
    var q = new URLSearchParams(location.search).get('lang');
    if (q && supported.indexOf(q) > -1) return q;
    try {
      var s = localStorage.getItem('zs-lang');
      if (s && supported.indexOf(s) > -1) return s;
    } catch (e) {}
    var n = (navigator.language || 'de').slice(0, 2).toLowerCase();
    if (n === 'ua') n = 'uk';
    return supported.indexOf(n) > -1 ? n : 'de';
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
    try { localStorage.setItem('zs-lang', lang); } catch (e) {}
  }

  document.querySelectorAll('.lang button').forEach(function (b) {
    b.addEventListener('click', function () { apply(b.getAttribute('data-lang')); });
  });

  apply(pickLang());
})();
