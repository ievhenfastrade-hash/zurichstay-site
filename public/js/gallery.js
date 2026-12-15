/* Fullscreen gallery: tap a photo, swipe or use arrows, Esc/× to close. */
(function () {
  var items = [].slice.call(document.querySelectorAll('.gal img, .gal-lb img'));
  if (!items.length) return;
  var srcs = items.map(function (i) { return i.currentSrc || i.src; });
  var box = document.createElement('div');
  box.className = 'lb'; box.hidden = true;
  box.innerHTML = '<button class="lb-x" aria-label="Close">×</button><button class="lb-p" aria-label="Previous">‹</button><img alt=""><button class="lb-n" aria-label="Next">›</button><p class="lb-c"></p>';
  document.body.appendChild(box);
  var img = box.querySelector('img'), cnt = box.querySelector('.lb-c'), cur = 0, x0 = null;
  function show(i) { cur = (i + srcs.length) % srcs.length; img.src = srcs[cur]; cnt.textContent = (cur + 1) + ' / ' + srcs.length; }
  function open(i) { show(i); box.hidden = false; document.documentElement.style.overflow = 'hidden'; }
  function close() { box.hidden = true; document.documentElement.style.overflow = ''; }
  items.forEach(function (el, i) { el.parentNode.style.cursor = 'zoom-in'; el.parentNode.addEventListener('click', function () { open(i); }); });
  box.querySelector('.lb-x').onclick = close;
  box.querySelector('.lb-p').onclick = function (e) { e.stopPropagation(); show(cur - 1); };
  box.querySelector('.lb-n').onclick = function (e) { e.stopPropagation(); show(cur + 1); };
  box.addEventListener('click', function (e) { if (e.target === box) close(); });
  document.addEventListener('keydown', function (e) { if (box.hidden) return; if (e.key === 'Escape') close(); if (e.key === 'ArrowLeft') show(cur - 1); if (e.key === 'ArrowRight') show(cur + 1); });
  box.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
  box.addEventListener('touchend', function (e) { if (x0 === null) return; var d = e.changedTouches[0].clientX - x0; if (Math.abs(d) > 40) show(cur + (d < 0 ? 1 : -1)); x0 = null; });
})();
