/* Booking request: nights, availability status from data/availability.json, starting price. */
(function () {
  var form = document.getElementById('buchung');
  if (!form) return;
  var op = form.getAttribute('data-operator');
  var cat = form.elements.kategorie, from = form.elements.anreise, to = form.elements.abreise;
  var box = document.getElementById('b-status');
  var data = null;
  var today = new Date().toISOString().slice(0, 10);
  from.min = today; to.min = today;

  function t(k) {
    var l = document.documentElement.lang || 'de';
    var d = (window.I18N[l] || window.I18N.de);
    return d[k] != null ? d[k] : k;
  }
  function chf(n) { return 'CHF ' + String(n).replace(/\B(?=(\d{3})+(?!\d))/g, "'"); }

  function update() {
    if (from.value) to.min = from.value;
    if (!from.value || !to.value || to.value <= from.value) { box.hidden = true; return; }
    var nights = Math.round((new Date(to.value) - new Date(from.value)) / 864e5);
    var lines = [nights + ' ' + t('bk.nights')];
    var cls = 'ask';
    var o = data && data[op];
    if (o && o.updated) {
      var c = (o.categories || {})[cat.value] || { blocked: [] };
      var busy = c.blocked.some(function (b) { return from.value < b[1] && to.value > b[0]; });
      cls = busy ? 'busy' : 'free';
      lines.push(t(busy ? 'bk.busy' : 'bk.free') + ' (' + t('bk.asof') + ' ' + o.updated.split('-').reverse().join('.') + ')');
    } else {
      lines.push(t('bk.ask'));
    }
    if (nights < 7) lines.push(t('bk.pshort'));
    else if (nights < 30) lines.push(t('bk.pfrom') + ' ' + chf(nights * 160) + ' ' + t('bk.pfee'));
    else lines.push(t('bk.pmonth'));
    box.className = 'b-status ' + cls;
    box.innerHTML = lines.map(function (l, i) { return i ? '<span>' + l + '</span>' : '<strong>' + l + '</strong>'; }).join('');
    box.hidden = false;
  }

  [cat, from, to].forEach(function (el) { el.addEventListener('change', update); });
  document.querySelectorAll('.lang button').forEach(function (b) { b.addEventListener('click', function () { setTimeout(update, 0); }); });
  fetch('data/availability.json').then(function (r) { return r.json(); }).then(function (j) { data = j; update(); }).catch(function () {});
})();
