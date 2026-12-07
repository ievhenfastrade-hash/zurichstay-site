/* Mobile menu for pages without the full script bundle (legal pages, thank-you page) */
(function () {
  var top = document.querySelector('.top'), btn = document.querySelector('.menu-btn');
  if (!top || !btn) return;
  btn.addEventListener('click', function () {
    var open = !top.classList.contains('open');
    top.classList.toggle('open', open);
    btn.setAttribute('aria-expanded', open ? 'true' : 'false');
  });
})();
