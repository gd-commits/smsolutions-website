/* Spend Matters v6 — shared helpers (mobile menu, reveal) and the
   Fabrics page collection with filters. No data leaves the browser. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  // Close the mobile menu after a link is chosen
  $$('.mnav .panel a').forEach(function (a) {
    a.addEventListener('click', function () { var d = a.closest('details'); if (d) d.removeAttribute('open'); });
  });

  // Reveal on scroll (the home page has its own; this covers other pages)
  function reveal(els) {
    if (!('IntersectionObserver' in window)) { els.forEach(function (e) { e.classList.add('in'); }); return; }
    var io = new IntersectionObserver(function (en) {
      en.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
    els.forEach(function (e) { io.observe(e); });
  }
  if (!document.getElementById('gl')) reveal($$('.rv'));

  // ---------- Fabrics collection ----------
  var data = window.SMS_FABRICS, box = $('#fcards');
  if (!data || !box) return;
  var fam = 'all', wt = 'all';
  var MAIL = 'INFO@SMSOLUTIONS.NET.IN';

  function band(g) { return g < 200 ? 'l' : (g < 400 ? 'm' : 'h'); }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]; }); }
  function mailto(f) {
    var subj = 'Header request – ' + f.code + ' ' + f.name;
    var body = 'Hello,\n\nPlease send a header of ' + f.code + ' (' + f.name + ', ' + f.comp + ', ' + f.gsm +
      ' g/m²) with a price.\n\nName:\nCompany:\nCourier address:\n\nThank you.';
    return 'mailto:' + MAIL + '?subject=' + encodeURIComponent(subj) + '&body=' + encodeURIComponent(body);
  }
  function card(f) {
    return '<article class="fcard">' +
      '<div class="pic"><img class="main" src="assets/fabrics/' + f.code + '.jpg" alt="' + esc(f.name) + '" loading="lazy" width="480" height="616">' +
      '<img class="macro" src="assets/fabrics/' + f.code + '-macro.jpg" alt="Close-up of the weave" loading="lazy" width="280" height="280">' +
      '<span class="code">' + f.code + '</span></div>' +
      '<div class="body"><h3>' + esc(f.name) + '</h3><dl>' +
      '<dt>Composition</dt><dd>' + esc(f.comp) + '</dd>' +
      '<dt>Weave</dt><dd>' + esc(f.weave) + '</dd>' +
      '<dt>Weight</dt><dd>' + f.gsm + ' g/m²</dd>' +
      '<dt>Width</dt><dd>' + esc(f.width) + '</dd>' +
      (f.finish ? '<dt>Finish</dt><dd>' + esc(f.finish) + '</dd>' : '') +
      '</dl><p class="use">' + esc(f.use) + '</p>' +
      '<a class="btn-solid req" href="' + mailto(f) + '">Request a header</a></div></article>';
  }
  function render() {
    var list = data.filter(function (f) {
      return (fam === 'all' || f.fam === fam) && (wt === 'all' || band(f.gsm) === wt);
    });
    box.innerHTML = list.length ? list.map(card).join('') : '<p class="empty">No qualities match these filters.</p>';
    $('#fcount').textContent = list.length + (list.length === 1 ? ' quality' : ' qualities');
  }
  function wire(id, attr, set) {
    $$('#' + id + ' button').forEach(function (b) {
      b.addEventListener('click', function () {
        $$('#' + id + ' button').forEach(function (x) { x.classList.remove('on'); });
        b.classList.add('on'); set(b.getAttribute(attr)); render();
      });
    });
  }
  wire('ff', 'data-f', function (v) { fam = v; });
  wire('fw', 'data-w', function (v) { wt = v; });
  render();
})();
