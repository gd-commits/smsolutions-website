/* Visitor analytics for www.smsolutions.net.in (Google Analytics 4 G-H9K2PVRR2Z + Microsoft Clarity zyi7mhnjwj).
   Records: page views (incl. which fabric), swatch-request adds, request/enquiry form sends,
   WhatsApp / email / phone clicks, and buyer links (?b=<buyer>). Cookie choice bar for UK/EU rules. */
(function () {
  var g = window.gtag || function () {};
  // Microsoft Clarity (session recordings + heatmaps), project zyi7mhnjwj
  (function (c, l, a, r, i, t, y) {
    c[a] = c[a] || function () { (c[a].q = c[a].q || []).push(arguments); };
    t = l.createElement(r); t.async = 1; t.src = 'https://www.clarity.ms/tag/' + i;
    y = l.getElementsByTagName(r)[0]; y.parentNode.insertBefore(t, y);
  })(window, document, 'clarity', 'script', 'zyi7mhnjwj');
  var cl = window.clarity;
  var ls = { get: function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } },
             set: function (k, v) { try { localStorage.setItem(k, v); } catch (e) {} } };
  var qs = new URLSearchParams(location.search);

  // buyer links: www.smsolutions.net.in/?b=jab
  var b = (qs.get('b') || '').toLowerCase().replace(/[^a-z0-9_-]/g, '').slice(0, 40);
  if (b) ls.set('sms_buyer', b);
  var buyer = b || ls.get('sms_buyer');
  if (buyer) { g('set', 'user_properties', { buyer: buyer }); cl('set', 'buyer', buyer); }
  if (b) g('event', 'buyer_visit', { buyer: b });

  // which fabric was opened
  if (/fabric\.html$/.test(location.pathname) && qs.get('q')) {
    g('event', 'view_item', { item_id: qs.get('q'), buyer: buyer || undefined });
  }

  document.addEventListener('click', function (e) {
    var t = e.target.closest && e.target.closest('a,[data-add]');
    if (!t) return;
    if (t.dataset && t.dataset.add) { g('event', 'add_to_request', { item_id: t.dataset.add, buyer: buyer || undefined }); return; }
    var h = t.getAttribute('href') || '';
    if (/^https:\/\/(wa\.me|api\.whatsapp\.com)/.test(h)) g('event', 'whatsapp_click', { buyer: buyer || undefined });
    else if (/^mailto:/.test(h)) g('event', 'email_click', { buyer: buyer || undefined });
    else if (/^tel:/.test(h)) g('event', 'phone_click', { buyer: buyer || undefined });
  }, true);

  document.addEventListener('submit', function (e) {
    var f = e.target; if (!f || f.tagName !== 'FORM') return;
    g('event', 'generate_lead', { form_id: f.id || 'form', buyer: buyer || undefined });
  }, true);

  // cookie choice bar
  var c = ls.get('sms_consent');
  if (c === 'yes') cl('consent'); else if (c === 'no') cl('consent', false);
  if (c === 'yes' || c === 'no') return;
  var st = document.createElement('style');
  st.textContent = '.ckbar{position:fixed;left:16px;right:16px;bottom:16px;max-width:420px;z-index:200;background:#fff;color:#1d1d1f;border:1px solid #e5e5ea;border-radius:16px;box-shadow:0 10px 30px rgba(0,0,0,.12);padding:16px 18px;font:14px/1.45 Inter,system-ui,sans-serif}' +
    '.ckbar p{margin:0 0 12px}.ckbar .r{display:flex;gap:8px}.ckbar button{flex:1;border-radius:980px;padding:9px 14px;font:600 14px Inter,system-ui,sans-serif;cursor:pointer;border:1px solid #0071e3}' +
    '.ckbar .y{background:#0071e3;color:#fff}.ckbar .n{background:#fff;color:#0071e3}';
  document.head.appendChild(st);
  var d = document.createElement('div'); d.className = 'ckbar'; d.setAttribute('role', 'dialog'); d.setAttribute('aria-label', 'Cookie choice');
  d.innerHTML = '<p>We use analytics cookies to see which fabrics visitors look at, so we can improve our collection. No advertising.</p><div class="r"><button type="button" class="y">Accept</button><button type="button" class="n">Decline</button></div>';
  function done(ok) { ls.set('sms_consent', ok ? 'yes' : 'no'); g('consent', 'update', { analytics_storage: ok ? 'granted' : 'denied' }); if (ok) cl('consent'); else cl('consent', false); d.remove(); }
  d.querySelector('.y').onclick = function () { done(true); };
  d.querySelector('.n').onclick = function () { done(false); };
  (document.body ? Promise.resolve() : new Promise(function (r) { document.addEventListener('DOMContentLoaded', r); })).then(function () { document.body.appendChild(d); });
})();
