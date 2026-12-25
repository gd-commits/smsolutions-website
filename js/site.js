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
  const base = c => String(c).split(':')[0];
  const colOf = c => String(c).split(':')[1] || '';
  const byCode = c => DATA.find(f => f.code === base(c));
  const spec = f => [f.comp, f.gsm ? f.gsm + ' g/m²' : ''].filter(Boolean).join(' · ') || f.type;
  const label = c => { const f = byCode(c), k = colOf(c); return f.name + (k ? ' — ' + k : ''); };
  const T = c => `assets/fabrics/${c}-t.jpg`, L = c => `assets/fabrics/${c}.jpg`, K = f => f.img || f.code;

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
    const lines = list.map(c => { const f = byCode(c); return `- ${f.code} ${label(c)} (${spec(f)})`; }).join('\n');
    const subj = list.length ? `Swatch request: ${list.length} ${list.length === 1 ? 'quality' : 'qualities'}` : 'Swatch request';
    const needs = $$('.needs input:checked').map(i => '- ' + i.value).join('\n') || '- Physical swatch';
    const body = `Hello Gurudevan,\n\nPlease send the following for these qualities:\n${needs}\n\nQualities:\n${lines || '- (qualities)'}\n\nName:\nCompany:\nCountry:\nCourier address:\n\nThank you.`;
    return mailto(subj, body);
  }
  function plainList() {
    return list.map(c => { const f = byCode(c); return `${f.code} ${label(c)} (${spec(f)})`; }).join('\n');
  }
  function sync() {
    $$('.bagbtn').forEach(b => { b.classList.toggle('has', list.length > 0); $('b', b).textContent = list.length; });
    $$('[data-add]').forEach(b => { const on = has(b.dataset.add); b.classList.toggle('on', on); b.textContent = on ? (b.dataset.on || 'Added') : (b.dataset.off || 'Add to request'); });
    if (!drawer) return;
    $('.list', drawer).innerHTML = list.length ? list.map(c => {
      const f = byCode(c);
      const w = (f.ways || []).find(x => x.name === colOf(c) && x.img);
      return `<div class="it"><img src="${T(w ? w.img : K(f))}" alt=""><div><b>${esc(label(c))}</b><span>${f.code} · ${esc(spec(f))}</span></div><button type="button" data-rm="${esc(c)}">Remove</button></div>`;
    }).join('') : '<p class="none">Your request is empty.<br>Add qualities from the collection, or use the swatch request builder.</p>';
    $('.send', drawer).href = mailtoHref();
  }
  function toggle(c) {
    if (has(c)) { list = list.filter(x => x !== c); say('Removed from your request'); }
    else { list.push(c); say(`${label(c)} added to your swatch request`); }
    save(); sync();
  }
  const openDrawer = () => { if (!drawer) return; closeModal(); drawer.classList.add('open'); scrim.classList.add('open'); };
  const closeDrawer = () => { if (drawer) drawer.classList.remove('open'); if (!modal || !modal.classList.contains('open')) scrim && scrim.classList.remove('open'); };

  document.addEventListener('click', e => {
    const t = e.target.closest('[data-add],[data-rm],.bagbtn,[data-open-req],[data-close],[data-copy],[data-view]');
    if (!t) return;
    if (t.dataset.add) { e.preventDefault(); e.stopPropagation(); toggle(t.dataset.add); }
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
    $('#rq-replyto').value = v('rq-email');
    $('#rq-q').value = plainList();
    $('#rq-n').value = $$('.needs input:checked').map(i => i.value).join(', ') || 'Physical swatch';
    $('#rq-subject').value = `Swatch request: ${list.length} ${list.length === 1 ? 'quality' : 'qualities'} – ${v('rq-company')} (website)`;
  });

  /* ---------- v8.3: retry an image once if it fails to load ---------- */
  document.addEventListener('error', e => {
    const im = e.target;
    if (im.tagName !== 'IMG' || im.dataset.retry) return;
    im.dataset.retry = '1';
    setTimeout(() => { im.src = im.src.split('?')[0] + '?r=' + Date.now(); }, 400);
  }, true);

  /* ---------- v8: product card ---------- */
  const NEWC = f => ('new' in f) ? !!f.new : +f.code.slice(4) >= 127;
  const dotsHTML = (f, max = 6) => {
    if (!f.ways || !f.ways.length) return '';
    const d = f.ways.slice(0, max).map((w, i) => `<button type="button" class="dot" style="background:${w.hex}" data-way="${i}" title="${esc(w.name)}" aria-label="${esc(w.name)}"></button>`).join('');
    return `<div class="dots">${d}${f.ways.length > max ? `<span class="more-n">+${f.ways.length - max}</span>` : ''}</div>`;
  };
  const card = (f, i = 0) => `<a class="pc" href="fabric.html?q=${f.code}" data-code="${f.code}" style="animation-delay:${Math.min(i, 12) * 35}ms">
    <div class="im"><img src="${T(K(f))}" alt="${esc(f.name)}" loading="lazy" width="480" height="600">${f.cr ? '<span class="badge cr">© Our design</span>' : NEWC(f) ? '<span class="badge">New</span>' : ''}
      <button type="button" class="qa" data-add="${f.code}" data-off="+ Swatch" data-on="✓ Added">+ Swatch</button></div>
    <div class="tx"><h4>${esc(f.name)}</h4><span class="cd">${f.code}</span><span class="sp">${esc(spec(f))}</span>${dotsHTML(f)}</div></a>`;
  // hovering a colour dot on a card previews that colour
  document.addEventListener('mouseover', e => {
    const d = e.target.closest('.pc .dot'); if (!d) return;
    const pc = d.closest('.pc'), f = byCode(pc.dataset.code), w = f.ways[+d.dataset.way], img = $('.im img', pc);
    $$('.dot', pc).forEach(x => x.classList.toggle('on', x === d));
    if (w.img) { img.src = T(w.img); img.style.transformOrigin = ''; img.style.transform = ''; }
    else { img.src = T(w.src || K(f)); img.style.transformOrigin = `${w.fx * 100}% ${w.fy * 100}%`; img.style.transform = 'scale(2.4)'; }
  });
  document.addEventListener('mouseout', e => {
    const pc = e.target.closest('.pc'); if (!pc || pc.contains(e.relatedTarget)) return;
    const img = $('.im img', pc); if (!img) return;
    img.src = T(K(byCode(pc.dataset.code))); img.style.transform = ''; img.style.transformOrigin = '';
    $$('.dot', pc).forEach(x => x.classList.remove('on'));
  });
  document.addEventListener('click', e => {
    const d = e.target.closest('.pc .dot'); if (!d) return;
    e.preventDefault(); location.href = `fabric.html?q=${d.closest('.pc').dataset.code}&c=${d.dataset.way}`;
  });
  function openModal(code) { location.href = 'fabric.html?q=' + base(code); }
  function closeModal() {}
  function step() {}
  const modal = null;

  /* ---------- v8: catalogue ---------- */
  const pg = $('#pgrid');
  if (pg) {
    const TYPES = ['Plains', 'Linens & sheers', 'Textures', 'Stripes & checks', 'Prints'];
    const TONES = { 'Whites & ivories': '#f3efe6', 'Naturals': '#cdb896', 'Greys': '#a4a4a6', 'Yellows': '#e1bd52', 'Greens': '#7e9a6c', 'Blues': '#4f6f9a', 'Reds & rusts': '#a2452f',
      'Multicolour': 'conic-gradient(#c0392b,#e1bd52,#7e9a6c,#4f6f9a,#8e6aa8,#c0392b)' };
    const USES = ['Curtains', 'Upholstery', 'Cushions'];
    const st = { type: new Set(), tone: new Set(), use: new Set(), wt: new Set(), ways: false, q: '', sort: 'feat' };
    const band = g => !g ? '' : g < 200 ? 'Light, under 200 g/m²' : g < 400 ? 'Medium, 200–399 g/m²' : 'Heavy, 400 g/m² and up';
    const WTS = ['Light, under 200 g/m²', 'Medium, 200–399 g/m²', 'Heavy, 400 g/m² and up'];
    const fl = $('.filters');
    const box = (k, v) => `<label><input type="checkbox" data-k="${k}" value="${esc(v)}"> ${esc(v)} <em data-c="${k}|${esc(v)}"></em></label>`;
    fl.querySelector('#f-type').innerHTML = TYPES.map(v => box('type', v)).join('');
    fl.querySelector('#f-tone').innerHTML = Object.entries(TONES).map(([v, c]) => `<button type="button" data-tone="${esc(v)}"><i style="background:${c}"></i>${esc(v)}</button>`).join('');
    fl.querySelector('#f-use').innerHTML = USES.map(v => box('use', v)).join('');
    fl.querySelector('#f-wt').innerHTML = WTS.map(v => box('wt', v)).join('');
    const match = (f, skip) => (skip === 'type' || !st.type.size || st.type.has(f.type)) &&
      (skip === 'tone' || !st.tone.size || f.tone.some(t => st.tone.has(t))) &&
      (skip === 'use' || !st.use.size || f.uses.some(u => st.use.has(u))) &&
      (skip === 'wt' || !st.wt.size || st.wt.has(band(f.gsm))) &&
      (!st.ways || (f.ways && f.ways.length)) &&
      (!st.q || [f.code, f.name, f.type, f.comp, f.weave, f.desc, f.tone.join(' '), (f.ways || []).map(w => w.name).join(' ')].join(' ').toLowerCase().includes(st.q));
    function render() {
      let v = DATA.filter(f => match(f));
      if (st.sort === 'new') v = [...v].sort((a, b) => b.code.localeCompare(a.code));
      if (st.sort === 'az') v = [...v].sort((a, b) => a.name.localeCompare(b.name));
      if (st.sort === 'code') v = [...v].sort((a, b) => a.code.localeCompare(b.code));
      if (st.sort === 'feat') { const FT = ['SMS-128', 'SMS-155', 'SMS-149', 'SMS-160', 'SMS-173', 'SMS-164', 'SMS-111', 'SMS-157', 'SMS-175', 'SMS-162', 'SMS-169', 'SMS-153'], ORD = ['Prints', 'Stripes & checks', 'Textures', 'Linens & sheers', 'Plains'];
        const r = f => FT.includes(f.code) ? FT.indexOf(f.code) : 100 + ORD.indexOf(f.type) * 1000 + (999 - +f.code.slice(4));
        v = [...v].sort((a, b) => r(a) - r(b)); }
      pg.innerHTML = v.length ? v.map(card).join('') : '<p class="empty">No qualities match these filters. <button type="button" class="clearf" data-clear>Clear all filters</button></p>';
      $('#count').textContent = `${v.length} of ${DATA.length} qualities`;
      $$('em[data-c]', fl).forEach(em => {
        const [k, val] = em.dataset.c.split('|');
        const n = DATA.filter(f => match(f, k) && (k === 'type' ? f.type === val : k === 'use' ? f.uses.includes(val) : band(f.gsm) === val)).length;
        em.textContent = n; em.parentNode.classList.toggle('zero', !n);
      });
      const chips = [...['type', 'tone', 'use', 'wt'].flatMap(k => [...st[k]].map(v => [k, v])), ...(st.ways ? [['ways', 'Several colourways']] : [])];
      $('.chips').innerHTML = chips.map(([k, v]) => `<button type="button" class="chip" data-k="${k}" data-v="${esc(v)}">${esc(v)} <b>×</b></button>`).join('');
      $$('button[data-tone]', fl).forEach(b => b.classList.toggle('on', st.tone.has(b.dataset.tone)));
      $$('input[data-k]', fl).forEach(i => i.checked = st[i.dataset.k].has(i.value));
      $('#f-ways').checked = st.ways;
      sync();
      try { history.replaceState(null, '', location.pathname + location.hash); } catch (e) {}
    }
    fl.addEventListener('change', e => {
      const i = e.target;
      if (i.id === 'f-ways') st.ways = i.checked;
      else if (i.dataset.k) i.checked ? st[i.dataset.k].add(i.value) : st[i.dataset.k].delete(i.value);
      render();
    });
    fl.addEventListener('click', e => {
      const b = e.target.closest('button[data-tone]'); if (!b) return;
      const v = b.dataset.tone; st.tone.has(v) ? st.tone.delete(v) : st.tone.add(v); render();
    });
    document.addEventListener('click', e => {
      const c = e.target.closest('.chip');
      if (c) { c.dataset.k === 'ways' ? st.ways = false : st[c.dataset.k].delete(c.dataset.v); render(); }
      if (e.target.closest('[data-clear]')) { ['type', 'tone', 'use', 'wt'].forEach(k => st[k].clear()); st.ways = false; st.q = ''; $('#q').value = ''; render(); }
      if (e.target.closest('.fbtn')) fl.classList.add('open');
      if (e.target.closest('[data-fclose]')) fl.classList.remove('open');
    });
    $('#q').addEventListener('input', e => { st.q = e.target.value.trim().toLowerCase(); render(); });
    $('#sort').addEventListener('change', e => { st.sort = e.target.value; render(); });
    $$('.density button').forEach(b => b.addEventListener('click', () => {
      $$('.density button').forEach(x => x.classList.toggle('on', x === b)); pg.style.setProperty('--cols', b.dataset.cols);
    }));
    // deep links: fabrics.html?type=Prints  or  #SMS-143 (old links)
    const P = new URLSearchParams(location.search);
    if (P.get('type')) st.type.add(P.get('type'));
    if (P.get('tone')) st.tone.add(P.get('tone'));
    const h = decodeURIComponent(location.hash.slice(1));
    if (byCode(h)) { location.replace('fabric.html?q=' + h); }
    render();
    window.addEventListener('claude:export', e => e.detail && e.detail.setRows && e.detail.setRows('#pgrid',
      DATA.map(f => ({ Code: f.code, Quality: f.name, Type: f.type, Colours: (f.ways || []).map(w => w.name).join(', '), Composition: f.comp, 'Weight (g/m²)': f.gsm || '', Width: f.width, Finish: f.finish }))));
  }

  /* ---------- v8: product page ---------- */
  const pdp = $('#pdp');
  if (pdp) {
    const P = new URLSearchParams(location.search);
    let f = byCode(P.get('q') || '') || DATA[0];
    const i0 = DATA.indexOf(f), prev = DATA[(i0 - 1 + DATA.length) % DATA.length], next = DATA[(i0 + 1) % DATA.length];
    document.title = `${f.name} (${f.code}) — Spend Matters Solutions`;
    $('.crumbs').innerHTML = `<a href="fabrics.html#collection">Fabrics</a> / <a href="fabrics.html?type=${encodeURIComponent(f.type)}#collection">${esc(f.type)}</a> / ${esc(f.name)}`;
    const ways = f.ways || [];
    const rows = [['Composition', f.comp], ['Construction', f.weave], ['Weight', f.gsm ? f.gsm + ' g/m²' : ''], ['Width', f.width && f.width !== 'On request' ? f.width : ''],
      ['Yarn', f.yarn], ['Finish', f.finish], ['Suggested use', f.use], ['Colourways', ways.length ? ways.map(w => w.name).join(', ') : ''], ['Supply', 'Greige, PFP / RFD, piece-dyed or finished to your design'], ['Martindale', 'Recommendation given on confirmation of the final quality']].filter(r => r[1]);
    pdp.innerHTML = `
      <div class="gal">
        <div class="zoom" id="zoom" tabindex="0" aria-label="Fabric image. Hover to zoom, click for full screen."><img id="mainimg" src="${L(K(f))}" alt="${esc(f.name)}" width="${f.w}" height="${f.h}"><div class="lens"></div>${f.cr ? '<span class="wm">© Spend Matters · copyrighted design</span>' : ''}<span class="zhint">Hover to zoom · click for full screen</span></div>
        ${(f.views || []).length || ways.some(w => w.img) ? `<div class="thumbs"><button type="button" class="on" data-ti="-1"><img src="${T(K(f))}" alt="Main view"></button>${(f.views || []).map(v => `<button type="button" data-view="${v.img}"><img src="${T(v.img)}" alt="${esc(v.name)}" title="${esc(v.name)}"></button>`).join('')}${ways.map((w, i) => w.img ? `<button type="button" data-ti="${i}"><img src="${T(w.img)}" alt="${esc(w.name)}"></button>` : '').join('')}</div>` : ''}
      </div>
      <div class="info">
        <p class="eyebrow">${f.code} · ${esc(f.type)}${NEWC(f) ? ' · New' : ''}</p>
        <h1>${esc(f.name)}</h1>
        <p class="desc">${esc(f.desc || '')}</p>
        ${ways.length ? `<div class="colours"><h6>Colour: <b id="cname">All colours</b></h6><div class="dots">${ways.map((w, i) => `<button type="button" class="dot" style="background:${w.hex}" data-way="${i}" title="${esc(w.name)}" aria-label="${esc(w.name)}"></button>`).join('')}</div></div>` : ''}
        ${f.ok ? `<div class="specs"><dl>${rows.map(r => `<dt>${r[0]}</dt><dd>${esc(r[1])}</dd>`).join('')}</dl></div>`
               : `<div class="pending"><b>Full specification on its way</b>Composition, weight and width for this new quality are being confirmed. Add it to your request and we will send the technical data sheet with the swatch.</div>`}
        ${f.cr ? `<div class="crn"><b>© Copyrighted design</b>This design was developed and produced by us for one of our customers. It is shown as an example of what we can make and may not be copied or used for any purpose. We will develop a design for you from your mood board, season or theme.</div>` : ''}
        <div class="buy"><button type="button" class="btn" id="addbtn" data-add="${f.code}" data-off="${f.cr ? 'Request a similar development' : 'Add swatch to request'}" data-on="✓ Added to request">${f.cr ? 'Request a similar development' : 'Add swatch to request'}</button><button type="button" class="btn ghost" data-open-req>View request</button></div>
        <ul class="assure"><li>Free swatch, labelled with its specification</li><li>Technical data sheet on request</li><li>Mill-direct from our own looms</li><li>AQL 4.0 inspection before shipment</li></ul>
        <div class="pnav"><a href="fabric.html?q=${prev.code}"><img src="${T(prev.code)}" alt="">‹ ${esc(prev.name)}</a><a class="nx" href="fabric.html?q=${next.code}"><img src="${T(next.code)}" alt="">${esc(next.name)} ›</a></div>
      </div>`;
    // related
    const rel = DATA.filter(x => x.type === f.type && x !== f).slice(0, 8);
    $('#related-h').textContent = `More ${f.type.toLowerCase()}`;
    $('#related .pgrid').innerHTML = rel.map(card).join('');
    // zoom: magnify to the photo's real resolution, never beyond it
    const zoom = $('#zoom'), main = $('#mainimg'), lens = $('.lens', zoom);
    let src = L(K(f));
    const setLens = () => { lens.style.backgroundImage = `url("${src}")`; };
    setLens();
    zoom.addEventListener('mousemove', e => {
      const r = zoom.getBoundingClientRect();
      const nw = main.naturalWidth || f.w, scale = Math.max(2, nw / r.width);
      const W = r.width * scale, H = W * (main.naturalHeight || f.h) / (main.naturalWidth || f.w);
      const x = (e.clientX - r.left) / r.width, y = (e.clientY - r.top) / r.height;
      lens.style.backgroundSize = `${W}px ${H}px`;
      lens.style.backgroundPosition = `${-(W - r.width) * x}px ${-(H - r.height) * y}px`;
      zoom.classList.add('z');
    });
    zoom.addEventListener('mouseleave', () => zoom.classList.remove('z'));
    const viewer = document.createElement('div'); viewer.className = 'viewer';
    viewer.innerHTML = '<button type="button" class="x" aria-label="Close">×</button><img alt="">';
    document.body.appendChild(viewer);
    zoom.addEventListener('click', () => { $('img', viewer).src = src; viewer.classList.add('open'); document.body.style.overflow = 'hidden'; });
    viewer.addEventListener('click', () => { viewer.classList.remove('open'); document.body.style.overflow = ''; });
    // colourways
    const addb = $('#addbtn');
    function pick(i) {
      $$('.info .dot').forEach(d => d.classList.toggle('on', +d.dataset.way === i));
      $$('.thumbs button').forEach(b => b.classList.toggle('on', +b.dataset.ti === i));
      const w = ways[i];
      $('#cname') && ($('#cname').textContent = w ? w.name : 'All colours');
      main.style.transform = ''; main.style.transformOrigin = '';
      if (w && w.img) { src = L(w.img); main.src = src; }
      else { src = L(w && w.src ? w.src : K(f)); main.src = src; if (w) { main.style.transformOrigin = `${w.fx * 100}% ${w.fy * 100}%`; main.style.transform = 'scale(2.4)'; } }
      setLens();
      addb.dataset.add = w ? `${f.code}:${w.name}` : f.code;
      sync();
    }
    pdp.addEventListener('click', e => {
      const v = e.target.closest('[data-view]');
      if (v) { pick(-1); src = L(v.dataset.view); main.src = src; setLens(); $$('.thumbs button').forEach(b => b.classList.toggle('on', b === v)); return; }
      const d = e.target.closest('.dot,[data-ti]'); if (!d) return;
      pick(d.dataset.way !== undefined ? +d.dataset.way : +d.dataset.ti);
    });
    if (P.get('c') !== null && ways[+P.get('c')]) pick(+P.get('c'));
    document.addEventListener('keydown', e => {
      if (e.target.matches('input,textarea')) return;
      if (e.key === 'ArrowRight') location.href = `fabric.html?q=${next.code}`;
      if (e.key === 'ArrowLeft') location.href = `fabric.html?q=${prev.code}`;
    });
    sync();
  }

  /* ---------- home shelf ---------- */
  const shelf = $('#shelf');
  if (shelf) {
    const pick = ['SMS-155', 'SMS-128', 'SMS-111', 'SMS-160', 'SMS-149', 'SMS-173', 'SMS-164', 'SMS-113', 'SMS-175', 'SMS-162', 'SMS-169', 'SMS-157'];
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
      if (miss.length) { e.preventDefault(); err.textContent = 'Please add your name, company and email so we can reply.'; $('#' + miss[0]).focus(); return; }
      if (!/^\S+@\S+\.\S+$/.test(val('dv-email'))) { e.preventDefault(); err.textContent = 'Please check your email address.'; $('#dv-email').focus(); return; }
      $('#dv-replyto').value = val('dv-email');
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
