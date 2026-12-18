// Small enhancements; the page works without them.
(function () {
  // Tooltips for skill bars and activity columns (hover and keyboard focus)
  document.querySelectorAll('.barlist, .chart').forEach(function (box) {
    var tip = document.createElement('div');
    tip.className = 'tip';
    tip.hidden = true;
    box.appendChild(tip);
    box.querySelectorAll('[data-tip-title]').forEach(function (el) {
      function show() {
        var b = document.createElement('b');
        b.textContent = el.dataset.tipTitle;
        var s = document.createElement('span');
        s.textContent = el.dataset.tipBody;
        tip.replaceChildren(b, s);
        tip.hidden = false;
        var r = el.getBoundingClientRect(), p = box.getBoundingClientRect();
        if (el.classList.contains('col')) {
          var left = r.left - p.left + r.width / 2 - tip.offsetWidth / 2;
          tip.style.left = Math.max(0, Math.min(left, p.width - tip.offsetWidth)) + 'px';
          tip.style.top = Math.max(0, r.top - p.top - tip.offsetHeight + 12) + 'px';
        } else {
          tip.style.left = '0px';
          tip.style.top = (r.bottom - p.top + 6) + 'px';
        }
      }
      function hide() { tip.hidden = true; }
      el.addEventListener('mouseenter', show);
      el.addEventListener('focus', show);
      el.addEventListener('mouseleave', hide);
      el.addEventListener('blur', hide);
    });
  });

  // Project filter (segmented control)
  var buttons = Array.prototype.slice.call(document.querySelectorAll('.ftab'));
  var rows = document.querySelectorAll('.tbl tbody tr');
  buttons.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var g = btn.dataset.group || '';
      buttons.forEach(function (o) { o.setAttribute('aria-pressed', String(o === btn)); });
      rows.forEach(function (tr) { tr.hidden = !!g && tr.dataset.group !== g; });
    });
  });
})();
