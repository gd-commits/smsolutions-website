/* Spend Matters Solutions — v7 site script.
   Mobile menu, scroll reveal, the header-request list (kept in this browser only),
   the fabric catalogue with filters and a detail view, and the home-page shelf.
   Nothing is sent anywhere: requests open the visitor's own email app. */
{
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const DATA = window.SMS_FABRICS || [];
  const MAIL = 'gd@smsolutions.net.in', CC = 'info@smsolutions.net.in';
  const mailto = (subj, body) => `mailto:${MAIL}?cc=${CC}&subject=${encodeURIComponent(subj)}&body=${encodeURIComponent(body)}`;
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const byCode = c => DATA.find(f => f.code === c);
  const spec = f => `${f.comp} · ${f.gsm} g/m²`;

  /* ---------- mobile menu ---------- */
  const burger = $('.burger'), mp = $('.mpanel');
  if (burger && mp) {
    burger.addEventListener('click', () => {
      const o = mp.classList.toggle('open');
      burger.setAttribute('aria-expanded', o);
      document.body.style.overflow = o ? 'hidden' : '';
    });
    $$('a', mp).forEach(a => a.addEventListener('click', () => { mp.classList.remove('open'); document.body.style.overflow = ''; }));
  }

  /* ---------- reveal ---------- */
  const io = 'IntersectionObserver' in window ? new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
  }), { threshold: .1, rootMargin: '0px 0px -40px 0px' }) : null;
  const watch = els => els.forEach(el => io ? io.observe(el) : el.classList.add('in'));
  watch($$('.rv'));

  /* ---------- toast ---------- */
  const toast = $('.toast');
  let tt;
  const say = msg => { if (!toast) return; toast.textContent = msg; toast.classList.add('show'); clearTimeout(tt); tt = setTimeout(() => toast.classList.remove('show'), 2200); };

  /* ---------- request list ---------- */
  let list = [];
  try { list = JSON.parse(localStorage.getItem('sms_req') || '[]').filter(byCode); } catch (e) { list = []; }
  const save = () => { try { localStorage.setItem('sms_req', JSON.stringify(list)); } catch (e) {} };
  const has = c => list.includes(c);
  const drawer = $('.drawer'), scrim = $('.scrim');

  function mailtoHref() {
    const lines = list.map(c => { const f = byCode(c); return `- ${f.code} ${f.name} (${spec(f)})`; }).join('\n');
    const subj = list.length ? `Swatch request: ${list.length} ${list.length === 1 ? 'quality' : 'qualities'}` : 'Swatch request';
    const needs = $$('.needs input:checked').map(i => '- ' + i.value).join('\n') || '- Physical swatch';
    const body = `Hello Gurudevan,\n\nPlease send the following for these qualities:\n${needs}\n\nQualities:\n${lines || '- (qualities)'}\n\nName:\nCompany:\nCountry:\nCourier address:\n\nThank you.`;
    return mailto(subj, body);
  }
  function plainList() {
    return list.map(c => { const f = byCode(c); return `${f.code} ${f.name} (${spec(f)})`; }).join('\n');
  }
  function sync() {
    $$('.bagbtn').forEach(b => { b.classList.toggle('has', list.length > 0); $('b', b).textContent = list.length; });
    $$('[data-add]').forEach(b => { const on = has(b.dataset.add); b.classList.toggle('on', on); b.textContent = on ? 'Added' : 'Add to request'; });
    if (!drawer) return;
    $('.list', drawer).innerHTML = list.length ? list.map(c => {
      const f = byCode(c);
      return `<div class="it"><img src="assets/fabrics/${f.code}.jpg" alt=""><div><b>${esc(f.name)}</b><span>${f.code} · ${esc(spec(f))}</span></div><button type="button" data-rm="${f.code}">Remove</button></div>`;
    }).join('') : '<p class="none">Your request is empty.<br>Add qualities from the collection, or use the swatch request builder.</p>';
    $('.send', drawer).href = mailtoHref();
  }
  function toggle(c) {
    if (has(c)) { list = list.filter(x => x !== c); say('Removed from your request'); }
    else { list.push(c); say(`${byCode(c).name} added to your swatch request`); }
    save(); sync();
  }
  const openDrawer = () => { if (!drawer) return; closeModal(); drawer.classList.add('open'); scrim.classList.add('open'); };
  const closeDrawer = () => { if (drawer) drawer.classList.remove('open'); if (!modal || !modal.classList.contains('open')) scrim && scrim.classList.remove('open'); };

  document.addEventListener('click', e => {
    const t = e.target.closest('[data-add],[data-rm],.bagbtn,[data-open-req],[data-close],[data-copy],[data-view]');
    if (!t) return;
    if (t.dataset.add) { e.stopPropagation(); toggle(t.dataset.add); }
    else if (t.dataset.rm) { toggle(t.dataset.rm); }
    else if (t.classList.contains('bagbtn') || 'openReq' in t.dataset) { openDrawer(); }
    else if ('close' in t.dataset) { closeDrawer(); closeModal(); }
    else if ('copy' in t.dataset) {
      const txt = `To: ${MAIL} (cc ${CC})\n\n${plainList() || ''}`;
      navigator.clipboard && navigator.clipboard.writeText(txt).then(() => say('List copied'), () => say(MAIL));
    }
    else if (t.dataset.view) { openModal(t.dataset.view); }
  });
  if (scrim) scrim.addEventListener('click', () => { closeDrawer(); closeModal(); });
  $$('.needs input').forEach(i => i.addEventListener('change', sync));
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape') { closeDrawer(); closeModal(); }
    if (modal && modal.classList.contains('open') && (e.key === 'ArrowRight' || e.key === 'ArrowLeft')) step(e.key === 'ArrowRight' ? 1 : -1);
  });

  /* ---------- request list form ---------- */
  const rq = $('#rq');
  if (rq) rq.addEventListener('submit', e => {
    const err = $('#rq-err'); err.textContent = '';
    const v = id => $('#' + id).value.trim();
    if (!list.length) { e.preventDefault(); err.textContent = 'Add at least one quality from the collection first.'; return; }
    if (!v('rq-name') || !v('rq-company') || !/^\S+@\S+\.\S+$/.test(v('rq-email'))) { e.preventDefault(); err.textContent = 'Please add your name, company and a valid email.'; return; }
    $('#rq-q').value = plainList();
    $('#rq-n').value = $$('.needs input:checked').map(i => i.value).join(', ') || 'Physical swatch';
    $('#rq-subject').value = `Swatch request: ${list.length} ${list.length === 1 ? 'quality' : 'qualities'} – ${v('rq-company')} (website)`;
  });

  /* ---------- fabric card ---------- */
  const card = f => `<article class="fc" data-view="${f.code}" tabindex="0" aria-label="${esc(f.name)}">
    <div class="ph"><img src="assets/fabrics/${f.code}.jpg" alt="${esc(f.name)}" loading="lazy" width="560" height="718"></div>
    <div class="bd"><span class="cd">${f.code} · ${esc(f.fam)}</span><h4>${esc(f.name)}</h4><span class="sp">${esc(spec(f))}</span>
    <div class="ac"><span class="more">Details</span><button type="button" class="add" data-add="${f.code}">Add to request</button></div></div></article>`;
  document.addEventListener('keydown', e => { if (e.key === 'Enter' && e.target.matches('.fc')) openModal(e.target.dataset.view); });

  /* ---------- detail modal ---------- */
  const modal = $('.modal');
  let cur = null, view = DATA;
  function openModal(code) {
    if (!modal) { location.href = 'fabrics.html#' + code; return; }
    const f = byCode(code); if (!f) return;
    cur = code;
    $('.pic img', modal).src = `assets/fabrics/${f.code}.jpg`;
    $('.pic img', modal).alt = f.name;
    $('.cd', modal).textContent = `${f.code} · ${f.fam}`;
    $('h3', modal).textContent = f.name;
    $('.use', modal).textContent = f.use;
    $('dl', modal).innerHTML = [['Composition', f.comp], ['Construction', f.weave], ['Weight', f.gsm + ' g/m²'], ['Width', f.width], ['Yarn', f.yarn], ['Finish', f.finish], ['Supply', 'PFP or RFD base, or finished to your design']]
      .filter(r => r[1]).map(r => `<dt>${r[0]}</dt><dd>${esc(r[1])}</dd>`).join('');
    $('[data-add]', modal).dataset.add = f.code;
    sync();
    modal.classList.add('open'); scrim.classList.add('open');
  }
  function closeModal() { if (modal) modal.classList.remove('open'); if (!drawer || !drawer.classList.contains('open')) scrim && scrim.classList.remove('open'); }
  function step(d) {
    const arr = view.length ? view : DATA; let i = arr.findIndex(f => f.code === cur);
    i = (i + d + arr.length) % arr.length; openModal(arr[i].code);
  }
  if (modal) { $('.prev', modal).addEventListener('click', () => step(-1)); $('.next', modal).addEventListener('click', () => step(1)); }

  /* ---------- catalogue ---------- */
  const grid = $('#grid');
  if (grid) {
    const st = { fam: 'all', wt: 'all', use: 'all', q: '' };
    const band = g => g < 200 ? 'l' : g < 400 ? 'm' : 'h';
    function render() {
      const q = st.q.trim().toLowerCase();
      view = DATA.filter(f => (st.fam === 'all' || f.fam === st.fam) && (st.wt === 'all' || band(f.gsm) === st.wt) &&
        (st.use === 'all' || f.uses.includes(st.use)) &&
        (!q || [f.code, f.name, f.comp, f.weave, f.use, f.fam].join(' ').toLowerCase().includes(q)));
      grid.innerHTML = view.length ? view.map(card).join('') : '<p class="empty">No qualities match. Try clearing a filter.</p>';
      $('#count').textContent = `Showing ${view.length} of ${DATA.length} qualities`;
      sync();
    }
    $$('.seg').forEach(seg => seg.addEventListener('click', e => {
      const b = e.target.closest('button'); if (!b) return;
      $$('button', seg).forEach(x => x.classList.toggle('on', x === b));
      st[seg.dataset.k] = b.dataset.v; render();
    }));
    $('#q').addEventListener('input', e => { st.q = e.target.value; render(); });
    render();
    const h = decodeURIComponent(location.hash.slice(1));
    if (byCode(h)) setTimeout(() => openModal(h), 300);
    window.addEventListener('claude:export', e => e.detail && e.detail.setRows && e.detail.setRows('#grid',
      DATA.map(f => ({ Code: f.code, Quality: f.name, Family: f.fam, Composition: f.comp, Construction: f.weave, 'Weight (g/m²)': f.gsm, Width: f.width, Finish: f.finish, Use: f.use }))));
  }

  /* ---------- home shelf ---------- */
  const shelf = $('#shelf');
  if (shelf) {
    const pick = ['SMS-111', 'SMS-113', 'SMS-101', 'SMS-110', 'SMS-106', 'SMS-122', 'SMS-119', 'SMS-114', 'SMS-108', 'SMS-116'];
    shelf.innerHTML = pick.map(byCode).filter(Boolean).map(card).join('');
    const by = () => shelf.firstElementChild.getBoundingClientRect().width + 18;
    $('.arrows .l').addEventListener('click', () => shelf.scrollBy({ left: -by() * 2, behavior: 'smooth' }));
    $('.arrows .r').addEventListener('click', () => shelf.scrollBy({ left: by() * 2, behavior: 'smooth' }));
    shelf.addEventListener('keydown', e => { if (e.key === 'ArrowRight') shelf.scrollBy({ left: by(), behavior: 'smooth' }); if (e.key === 'ArrowLeft') shelf.scrollBy({ left: -by(), behavior: 'smooth' }); });
  }

  /* ---------- swatch request builder ---------- */
  const dv = $('#dv');
  if (dv) {
    const vals = n => $$(`input[name="${n}"]:checked`, dv).map(i => i.value);
    const val = id => ($('#' + id) || {}).value || '';
    const w = $('#dv-weight'), wo = $('#dv-wout');
    function spec() {
      return [
        ['Fibre', vals('fibre').join(', ')], ['Construction', vals('cons').join(', ')], ['Weight', w.value + ' g/m² (approx.)'],
        ['Width', vals('width').join(', ')], ['Supply as', vals('supply').join(', ')], ['End use', vals('use').join(', ')],
        ['Performance', vals('perf').join(', ')], ['Quantity per colour', vals('qty').join(', ')], ['Closest quality', val('dv-ref')],
        ['Send me', vals('send').join(', ')]
      ];
    }
    function who() { return [['Name', val('dv-name')], ['Company', val('dv-company')], ['Country', val('dv-country')], ['Email', val('dv-email')], ['Notes', val('dv-notes')]]; }
    function text() {
      const s = spec().filter(r => r[1]).map(r => `${r[0]}: ${r[1]}`).join('\n');
      const p = who().map(r => `${r[0]}: ${r[1]}`).join('\n');
      return `Hello Gurudevan,\n\nPlease send a swatch to this specification:\n\n${s}\n\n${p}\n\n(Reference photo attached, if any.)\n\nThank you.`;
    }
    function upd() {
      wo.textContent = w.value + ' g/m²';
      $('#dv-out').innerHTML = spec().map(r => `<div><dt>${r[0]}</dt><dd${r[1] ? '' : ' class="nil"'}>${esc(r[1] || 'Not chosen')}</dd></div>`).join('');
      const subj = 'Swatch request' + (val('dv-company') ? ' – ' + val('dv-company') : '');
      $('#dv-send').href = mailto(subj, text());
    }
    dv.addEventListener('input', upd); dv.addEventListener('change', upd);
    dv.addEventListener('submit', e => {
      const err = $('#dv-err'); err.textContent = '';
      const miss = ['dv-name', 'dv-company', 'dv-email'].filter(id => !val(id).trim());
      const ph = $('#dv-photo').files[0];
      if (miss.length) { e.preventDefault(); err.textContent = 'Please add your name, company and email so we can reply.'; $('#' + miss[0]).focus(); return; }
      if (!/^\S+@\S+\.\S+$/.test(val('dv-email'))) { e.preventDefault(); err.textContent = 'Please check your email address.'; $('#dv-email').focus(); return; }
      if (ph && ph.size > 8 * 1024 * 1024) { e.preventDefault(); err.textContent = 'The photo is larger than 8 MB. Please choose a smaller one.'; return; }
      $('#dv-subject').value = 'Swatch request' + (val('dv-company') ? ' – ' + val('dv-company') : '') + ' (website)';
      $('#dv-hidden').innerHTML = spec().map(r => `<input type="hidden" name="${esc(r[0])}" value="${esc(r[1] || '—')}">`).join('');
      $$('.pills input', dv).forEach(i => i.disabled = true);
      $('#dv-submit').textContent = 'Sending…';
    });
    window.addEventListener('pageshow', () => { $$('.pills input', dv).forEach(i => i.disabled = false); $('#dv-submit').textContent = 'Send to SMS team'; });
    $('#dv-copy').addEventListener('click', () => {
      const t = `To: ${MAIL} (cc ${CC})\n\n` + text();
      navigator.clipboard && navigator.clipboard.writeText(t).then(() => say('Specification copied'), () => say('Copy did not work in this browser'));
    });
    $$('.pills input[type=radio]', dv).forEach(r => r.addEventListener('click', () => { if (r.dataset.was === '1') { r.checked = false; r.dataset.was = ''; upd(); } else { $$(`input[name="${r.name}"]`, dv).forEach(x => x.dataset.was = ''); r.dataset.was = '1'; } }));
    upd();
  }

  /* ---------- sub-nav highlight ---------- */
  const sl = $$('.snav nav a');
  if (sl.length && io) {
    const so = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) sl.forEach(a => a.classList.toggle('on', a.getAttribute('href') === '#' + e.target.id));
    }), { rootMargin: '-40% 0px -55% 0px' });
    sl.forEach(a => { const s = $(a.getAttribute('href')); if (s) so.observe(s); });
  }

  sync();
}
