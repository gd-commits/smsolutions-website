import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from parts import *
from parts import ROOT as R
import json as _j
mosaic_codes=["SMS-155","SMS-143","SMS-160","SMS-149","SMS-173","SMS-164","SMS-157","SMS-169","SMS-162","SMS-175","SMS-163","SMS-147"]
mosaic_b=["SMS-170","SMS-158","SMS-153","SMS-165","SMS-176","SMS-159","SMS-128","SMS-171","SMS-161","SMS-136","SMS-166","SMS-179"]
_nm={f['code']:f['name'] for f in F}; _own={"SMS-143":"SMS-128","SMS-147":"SMS-111"}
def _tile(c):
    q=_own.get(c,c); return f'<a href="fabric.html?q={q}"><img src="assets/fabrics/{c}-t.jpg" alt="" loading="lazy" width="480" height="600"><span>{_nm.get(q,"")}</span></a>'
mosaic=''.join(f'<div class="row{" r2" if i else ""}">'+''.join(_tile(c) for c in (row+row))+'</div>' for i,row in enumerate([mosaic_codes,mosaic_b]))
NWAYS=sum(1 for f in F if f.get('ways'))
refopts=''.join(f'<option value="{f["code"]} {f["name"]}">{f["code"]} · {f["name"]}</option>' for f in F)
# ---------------- HOME ----------------
home = head("Spend Matters Solutions — Woven Furnishing Fabrics",
 f"Woven cotton, linen and blended furnishing fabrics from India: 100+ qualities from {GMIN} to {GMAX} g/m², PFP and RFD bases and finished fabrics. Plus textile sourcing, inspection, compliance and technology.",
 "", "") + nav() + f'''
<main>
<section class="hero">
  <div class="wrap">
    <h1 class="rv">Woven furnishing fabrics.</h1>
    <p class="lede rv">Cotton, linen, silk and natural blends — plains, textures, stripes and prints — for curtains, upholstery and cushions. Woven at our own mill, or finished to your design.</p>
    <div class="ctas rv"><a class="btn" href="fabrics.html">Explore the collection</a><a class="more" href="#" data-open-req>Request free swatches</a></div>
  </div>
  <div class="mosaic" aria-label="A selection of qualities">{mosaic}</div>
</section>

<section class="band">
  <div class="wrap tiles">
    <div class="tile rv">
      <h3>The collection</h3>
      <p>100+ qualities in plains, textures, stripes and prints, from {GMIN} to {GMAX} g/m².</p>
      <div class="ctas"><a class="more" href="fabrics.html#collection">Browse all</a></div>
      <div class="mini">{''.join(f'<img src="assets/fabrics/{c}-t.jpg" alt="" loading="lazy">' for c in ["SMS-155","SMS-143","SMS-149","SMS-173"])}</div>
    </div>
    <div class="tile rv">
      <h3>Bases for print and dye</h3>
      <p>Satin, oxford, plain, slub and herringbone grounds, supplied PFP or RFD.</p>
      <div class="tags"><span>100% cotton</span><span>Cotton-linen</span><span>100% linen</span><span>Matka silk</span></div>
      <div class="ctas"><a class="more" href="fabrics.html#programme">See the programme</a></div>
      <div class="art two"><img src="assets/production/heavy_satin_2.jpg" alt="Cotton satin base" loading="lazy"><img src="assets/production/cl_satin_2.jpg" alt="Cotton-linen satin base" loading="lazy"></div>
    </div>
    <div class="tile rv">
      <h3>Under production</h3>
      <p>Real fabric from our looms today, ready to develop in your colours.</p>
      <div class="ctas"><a class="more" href="fabrics.html#production">See production</a></div>
      <div class="art"><img src="assets/production/oxford_2.jpg" alt="Cotton-linen oxford under production" loading="lazy"></div>
    </div>
    <div class="tile rv">
      <h3>Embroidered and printed</h3>
      <p>All-over embroidery and digital, pigment or discharge prints on our own bases.</p>
      <div class="tags"><span>Embroidery</span><span>Digital print</span><span>Pigment print</span><span>Discharge print</span></div>
      <div class="ctas"><a class="more" href="fabrics.html#finishes">Finishing options</a></div>
      <div class="art two"><img src="assets/fabrics/SMS-160-t.jpg" alt="Printed peacock design" loading="lazy"><img src="assets/fabrics/SMS-162-t.jpg" alt="Printed botanical design" loading="lazy"></div>
    </div>
  </div>
</section>

<section class="band alt">
  <div class="wrap shelf-head">
    <div><p class="eyebrow rv">Collection 2026/27</p><h2 class="rv">Explore the qualities.</h2></div>
    <div class="arrows"><button type="button" class="l" aria-label="Previous">‹</button><button type="button" class="r" aria-label="Next">›</button></div>
  </div>
  <div class="shelf" id="shelf" tabindex="0" aria-label="Featured qualities"></div>
  <div class="wrap"><div class="ctas" style="margin-top:14px"><a class="more" href="fabrics.html#collection">Explore the collection</a></div></div>
</section>

<section class="band">
  <div class="wrap">
    <div class="sec-head center"><p class="eyebrow rv">Working with us</p><h2 class="rv">From swatch to bulk order.</h2></div>
    <ol class="steps">
      <li class="rv"><b>Choose or send</b><span>Pick qualities from the collection, or send a cutting of a fabric you already buy.</span></li>
      <li class="rv"><b>Free swatches with prices</b><span>Each swatch is labelled with its full specification, so you can test it your way.</span></li>
      <li class="rv"><b>Sample yardage</b><span>Approve the handle and quality on a sample length before you commit.</span></li>
      <li class="rv"><b>Trial, then programme</b><span>A trial order first, then the full programme in your colours.</span></li>
    </ol>
  </div>
</section>

<section class="band alt" id="services">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow rv">Sourcing and technology services</p><h2 class="rv">Need more than fabric?</h2>
      <p class="lede rv">Twenty years inside textile and apparel supply chains. We also run sourcing, inspection, compliance and shipment follow-up for textile companies, with technology built around the way your team works.</p></div>
    <div class="svc">
      <a class="rv" href="services.html#sourcing"><b>Sourcing</b><span>Factory identification, qualification and negotiation across India, Bangladesh and China.</span></a>
      <a class="rv" href="services.html#inspection"><b>Quality and inspection</b><span>Fabric to final inspection, to your AQL.</span></a>
      <a class="rv" href="services.html#compliance"><b>Compliance</b><span>Audits, certificates and traceability, tracked.</span></a>
      <a class="rv" href="services.html#technology"><b>Technology</b><span>Department-specific AI and software, in your environment or ours.</span></a>
    </div>
    <div class="ctas rv"><a class="more" href="services.html">Explore services</a></div>
  </div>
</section>

<section class="band alt" id="about">
  <div class="wrap founder">
    <figure class="aboutpic rv"><img src="assets/production/heavy_satin_4.jpg" alt="Heavy cotton satin from our looms" loading="lazy"></figure>
    <div>
      <p class="eyebrow rv">About us</p>
      <h2 class="rv">Experienced people.<br>One point of contact.</h2>
      <p class="lede rv" style="margin-top:16px">Spend Matters Solutions has a team of more than 50 people, led by founder Gurudevan and five specialists in sourcing, weaving, processing and finishing, printing and embroidery. Between them they bring 20–30 years in woven furnishing fabrics, and they look after your follow-ups, development, production and quality from the first swatch to the last shipment.</p>
      <p class="rv" style="margin-top:14px;color:var(--mute);font-size:15px">Woven on our own looms at our sister concern, Creative Tex.</p>
      <div class="facts rv"><div><b>50+</b><span>people across our teams</span></div><div><b>20–30</b><span>years of specialist experience</span></div><div><b>100+</b><span>woven qualities</span></div></div>
    </div>
  </div>
</section>

{contact()}
</main>
''' + foot()

home = home.replace("<!--SEARCH-->",'<meta name="claude:search" content="Home page of Spend Matters Solutions, a supplier of woven cotton and linen furnishing fabrics from India. Clean white product-style layout with large fabric photos, a scrolling shelf of qualities and a swatch request builder.">')
open(R+'index.html','w').write(home)

# ---------------- FABRICS ----------------
cols=["Satin","Oxford","Plain","Slub","Herringbone"]
rows=[("100% cotton",cols),("Cotton-linen blend",cols),("100% linen",["Plain","Oxford"]),("Poly-cotton-linen",["Plain","Oxford"]),("Cotton-hemp blend",["Plain","Oxford"])]
prog='<tr><th>Base</th>'+''.join(f'<th>{c}</th>' for c in cols)+'</tr>'+''.join('<tr><td>'+n+'</td>'+''.join('<td><i title="Available"></i></td>' if c in h else '<td><em>—</em></td>' for c in cols)+'</tr>' for n,h in rows)
fams=list(dict.fromkeys(f['fam'] for f in F))
famb='<span class="lab">Type</span><button class="on" data-v="all">All</button>'+''.join(f'<button data-v="{x}">{x}</button>' for x in ["Heavy cottons & oxfords","Cotton-linen","Cottons","Linens","Blends & dobby"])
fab = head("Furnishing Fabric Collection — Spend Matters Solutions",
 f"100+ cotton, linen, silk and blended furnishing fabrics, {GMIN}–{GMAX} g/m², in plains, textures, stripes and prints. PFP and RFD bases, finished fabrics and free swatches. Browse, filter and request swatches.",
 "fabrics.html","") + nav("fabrics") + f'''
<div class="snav"><div class="wrap row"><strong>Fabrics</strong>
  <nav aria-label="Fabrics sections"><a href="#collection">Collection</a><a href="#develop">Swatch request</a><a href="#programme">Base programme</a><a href="#production">Under production</a><a href="#finishes">Finished fabrics</a><a href="#sampling">Sampling</a><a href="#quality">Quality</a></nav>
  <button type="button" class="btn small" data-open-req>Request swatches</button></div></div>
<main>
<section class="fhero">
  <div class="wrap">
    <p class="eyebrow rv">Collection 2026/27</p>
    <h1 class="rv">The collection.</h1>
    <p class="lede rv">100+ qualities in cotton, linen, silk and natural blends — plains, textures, stripes and prints. Browse a selection below and choose the ones that fit your range, or ask for anything you don't see. We send free swatches with prices.</p>
    <div class="ctas rv"><a class="btn" href="#collection">Browse qualities</a><a class="more" href="#programme">See the base programme</a></div>
  </div>
  <div class="mosaic" aria-label="A selection of qualities">{mosaic}</div>
  <div class="wrap"><div class="caps">
    <div class="rv"><b>Upholstery bases</b><span>Our specialism: heavy cottons, linens and blends from 210 to 630 g/m².</span></div>
    <div class="rv"><b>Embroidery</b><span>All-over and placement embroidery on our own woven bases.</span></div>
    <div class="rv"><b>All-over printing</b><span>Digital, pigment and discharge printing on cotton, linen and silk.</span></div>
    <div class="rv"><b>Martindale guidance</b><span>We recommend the right rub rating once your quality is confirmed.</span></div>
  </div></div>
</section>

<section class="band" id="collection">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow rv">Collection 2026/27</p><h2 class="rv">Every quality, in detail.</h2><p class="lede rv">Filter by type, colour and use. Open any quality to zoom into the weave, see its colour options and full specification.</p></div>
    <div class="cat">
      <aside class="filters" aria-label="Filters">
        <button type="button" class="x fclose" data-fclose aria-label="Close filters" style="display:none">×</button>
        <label class="search"><svg width="18" height="18" viewBox="0 0 24 24" fill="none"><circle cx="11" cy="11" r="7" stroke="currentColor" stroke-width="2"/><path d="m20 20-4-4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg><input id="q" type="search" placeholder="Search fabrics" aria-label="Search qualities"></label>
        <div class="fgrp"><h6>Type</h6><div id="f-type"></div></div>
        <div class="fgrp"><h6>Colour</h6><div class="tones" id="f-tone"></div></div>
        <div class="fgrp"><h6>End use</h6><div id="f-use"></div></div>
        <div class="fgrp"><h6>Weight</h6><div id="f-wt"></div></div>
        <div class="fgrp"><label><input type="checkbox" id="f-ways"> Has colour options</label></div>
        <button type="button" class="clearf" data-clear>Clear all filters</button>
        <button type="button" class="btn" data-fclose style="width:100%;margin-top:6px" hidden>Show results</button>
      </aside>
      <div>
        <div class="cat-bar">
          <button type="button" class="btn ghost small fbtn">Filters</button>
          <p class="count" id="count"></p>
          <select id="sort" class="sortsel" aria-label="Sort"><option value="feat">Sort: featured</option><option value="new">Newest first</option><option value="az">Name A–Z</option><option value="code">Quality code</option></select>
          <div class="density" aria-label="Grid size"><button type="button" data-cols="2" aria-label="Large">▢</button><button type="button" class="on" data-cols="3" aria-label="Medium">▦</button><button type="button" data-cols="4" aria-label="Small">▩</button></div>
          <div class="chips"></div>
        </div>
        <div class="crband"><b>© Copyrighted designs</b><span>Prints, stripes and patterned designs marked “© Our design” were developed and produced by us for our customers. They show what we can make and may not be copied or used for any purpose. Spend Matters will develop designs for you from your mood board, season or theme.</span></div>
        <div class="pgrid" id="pgrid"></div>
      </div>
    </div>
  </div>
</section>

<section class="band" id="develop">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow rv">Swatch request</p><h2 class="rv">Specify your fabric.<br>We send the swatch.</h2>
      <p class="lede rv">Choose the options that matter to you. We reply with a swatch, its technical data sheet and images — for one of our qualities, or a new development to your brief.</p></div>
    <form class="dv" id="dv" action="https://splitforms.com/api/submit" method="POST">
      <input type="hidden" name="access_key" value="8bb7e21434dc454dbd7c78b614f60ea8">
      <input type="hidden" name="subject" id="dv-subject" value="Swatch request from the website">
      <input type="hidden" name="from_name" value="SMS website">
      <input type="hidden" name="replyto" id="dv-replyto" value="">
      <input type="hidden" name="redirect" value="https://www.smsolutions.net.in/thanks.html">
      <input type="text" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
      <div id="dv-hidden"></div>
      <div class="dv-form">
        <fieldset><legend>Fibre</legend><div class="pills"><label class="pill"><input type="radio" name="fibre" id="dv-fibre-0" value="100% cotton"><span>100% cotton</span></label><label class="pill"><input type="radio" name="fibre" id="dv-fibre-1" value="Cotton-linen"><span>Cotton-linen</span></label><label class="pill"><input type="radio" name="fibre" id="dv-fibre-2" value="100% linen"><span>100% linen</span></label><label class="pill"><input type="radio" name="fibre" id="dv-fibre-3" value="Poly-cotton-linen"><span>Poly-cotton-linen</span></label><label class="pill"><input type="radio" name="fibre" id="dv-fibre-4" value="Cotton-hemp"><span>Cotton-hemp</span></label><label class="pill"><input type="radio" name="fibre" id="dv-fibre-5" value="Open to suggestion"><span>Open to suggestion</span></label></div></fieldset>
        <fieldset><legend>Construction</legend><div class="pills"><label class="pill"><input type="radio" name="cons" id="dv-cons-0" value="Satin"><span>Satin</span></label><label class="pill"><input type="radio" name="cons" id="dv-cons-1" value="Oxford"><span>Oxford</span></label><label class="pill"><input type="radio" name="cons" id="dv-cons-2" value="Plain"><span>Plain</span></label><label class="pill"><input type="radio" name="cons" id="dv-cons-3" value="Slub texture"><span>Slub texture</span></label><label class="pill"><input type="radio" name="cons" id="dv-cons-4" value="Herringbone twill"><span>Herringbone twill</span></label><label class="pill"><input type="radio" name="cons" id="dv-cons-5" value="Dobby"><span>Dobby</span></label><label class="pill"><input type="radio" name="cons" id="dv-cons-6" value="Yarn-dyed stripe or check"><span>Yarn-dyed stripe or check</span></label><label class="pill"><input type="radio" name="cons" id="dv-cons-7" value="Open to suggestion"><span>Open to suggestion</span></label></div></fieldset>
        <fieldset><legend>Weight <output id="dv-wout">300 g/m²</output></legend>
          <input type="range" id="dv-weight" min="100" max="620" step="10" value="300" aria-label="Target weight in grams per square metre">
          <div class="scale"><span>100 · light</span><span>300 · curtains</span><span>600 · upholstery</span></div></fieldset>
        <fieldset><legend>Width</legend><div class="pills"><label class="pill"><input type="radio" name="width" id="dv-width-0" value="140 cm"><span>140 cm</span></label><label class="pill"><input type="radio" name="width" id="dv-width-1" value="150 cm"><span>150 cm</span></label><label class="pill"><input type="radio" name="width" id="dv-width-2" value="280 cm (wide width)"><span>280 cm (wide width)</span></label><label class="pill"><input type="radio" name="width" id="dv-width-3" value="Open"><span>Open</span></label></div></fieldset>
        <fieldset><legend>Supply as <small>choose any</small></legend><div class="pills"><label class="pill"><input type="checkbox" name="supply" id="dv-supply-0" value="PFP (prepared for print)"><span>PFP (prepared for print)</span></label><label class="pill"><input type="checkbox" name="supply" id="dv-supply-1" value="RFD (ready for dyeing)"><span>RFD (ready for dyeing)</span></label><label class="pill"><input type="checkbox" name="supply" id="dv-supply-2" value="Piece-dyed"><span>Piece-dyed</span></label><label class="pill"><input type="checkbox" name="supply" id="dv-supply-3" value="Printed"><span>Printed</span></label><label class="pill"><input type="checkbox" name="supply" id="dv-supply-4" value="Embroidery"><span>Embroidery</span></label><label class="pill"><input type="checkbox" name="supply" id="dv-supply-5" value="Dobby"><span>Dobby</span></label><label class="pill"><input type="checkbox" name="supply" id="dv-supply-6" value="Tie and dye"><span>Tie and dye</span></label><label class="pill"><input type="checkbox" name="supply" id="dv-supply-7" value="Yarn-dyed (vat dyes)"><span>Yarn-dyed (vat dyes)</span></label></div></fieldset>
        <fieldset><legend>End use <small>choose any</small></legend><div class="pills"><label class="pill"><input type="checkbox" name="use" id="dv-use-0" value="Curtains"><span>Curtains</span></label><label class="pill"><input type="checkbox" name="use" id="dv-use-1" value="Upholstery"><span>Upholstery</span></label><label class="pill"><input type="checkbox" name="use" id="dv-use-2" value="Cushions"><span>Cushions</span></label><label class="pill"><input type="checkbox" name="use" id="dv-use-3" value="Bedding"><span>Bedding</span></label><label class="pill"><input type="checkbox" name="use" id="dv-use-4" value="Table linen"><span>Table linen</span></label></div></fieldset>
        <fieldset><legend>Performance needs <small>choose any</small></legend><div class="pills"><label class="pill"><input type="checkbox" name="perf" id="dv-perf-0" value="Rub test (Martindale)"><span>Rub test (Martindale)</span></label><label class="pill"><input type="checkbox" name="perf" id="dv-perf-1" value="Colour fastness"><span>Colour fastness</span></label><label class="pill"><input type="checkbox" name="perf" id="dv-perf-2" value="Shrinkage control"><span>Shrinkage control</span></label><label class="pill"><input type="checkbox" name="perf" id="dv-perf-3" value="Flame retardancy"><span>Flame retardancy</span></label></div></fieldset>
        <fieldset><legend>Quantity per colour</legend><div class="pills"><label class="pill"><input type="radio" name="qty" id="dv-qty-0" value="Under 500 m"><span>Under 500 m</span></label><label class="pill"><input type="radio" name="qty" id="dv-qty-1" value="500–2,000 m"><span>500–2,000 m</span></label><label class="pill"><input type="radio" name="qty" id="dv-qty-2" value="2,000–5,000 m"><span>2,000–5,000 m</span></label><label class="pill"><input type="radio" name="qty" id="dv-qty-3" value="Over 5,000 m"><span>Over 5,000 m</span></label></div></fieldset>
        <fieldset><legend>Closest quality in our collection <small>optional</small></legend>
          <select id="dv-ref"><option value="">None, or I will send a cutting</option>{refopts}</select></fieldset>
        <fieldset><legend>Send me</legend><div class="pills"><label class="pill"><input type="checkbox" name="send" id="dv-send-0" value="Physical swatch" checked><span>Physical swatch</span></label><label class="pill"><input type="checkbox" name="send" id="dv-send-1" value="Technical data sheet" checked><span>Technical data sheet</span></label><label class="pill"><input type="checkbox" name="send" id="dv-send-2" value="High-resolution images" checked><span>High-resolution images</span></label><label class="pill"><input type="checkbox" name="send" id="dv-send-3" value="Price (FOB)"><span>Price (FOB)</span></label></div></fieldset>
        <fieldset class="who"><legend>Your details</legend>
          <div class="fields">
            <label>Name *<input id="dv-name" name="Name" type="text" autocomplete="name" required></label>
            <label>Company *<input id="dv-company" name="Company" type="text" autocomplete="organization" required></label>
            <label>Country<input id="dv-country" name="Country" type="text" autocomplete="country-name"></label>
            <label>Email *<input id="dv-email" name="email" type="email" autocomplete="email" required></label>
            <label class="wide">Notes, colours or references<textarea id="dv-notes" name="Notes" rows="3" placeholder="Colour references, target price, delivery window"></textarea></label>
          </div></fieldset>
      </div>
      <aside class="dv-sum">
        <div class="card">
          <h3>Your specification</h3>
          <dl id="dv-out"></dl>
          <button type="submit" class="btn" id="dv-submit">Send to SMS team</button>
          <p class="err" id="dv-err" role="alert"></p>
          <p class="hint">Sent straight to the SMS team. We reply within one working day; reply to our email with any reference photos. Prefer email? <a id="dv-send" href="mailto:gd@smsolutions.net.in">Use your email app</a> or <button type="button" class="linkbtn" id="dv-copy">copy the specification</button>.</p>
        </div>
      </aside>
    </form>
  </div>
</section>

<section class="band" id="programme">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow rv">Our base programme</p><h2 class="rv">Clean bases for print and dye.</h2>
      <p class="lede rv">Our own core production, supplied PFP (prepared for print) or RFD (ready for dyeing), so your print and dye houses start from a consistent base.</p></div>
    <div class="prog rv" style="background:var(--alt)"><table>{prog}</table></div>
    <div class="legend"><span><b>PFP</b> Prepared for print</span><span><b>RFD</b> Ready for dyeing</span><span>Yarn-dyed qualities and other constructions are developed to your requirement.</span></div>
  </div>
</section>

<section class="band alt" id="production">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow rv">On our looms</p><h2 class="rv">Under production.</h2><p class="lede rv">Real photos of fabric in production now. Each can be supplied PFP or RFD, or developed in your colours.</p></div>
    <div class="prod">
      <figure class="rv"><img src="assets/production/lite_satin_3.jpg" alt="Lite cotton satin" loading="lazy"><figcaption><b>Lite cotton satin</b><span>Print and dye base</span></figcaption></figure>
      <figure class="rv"><img src="assets/production/heavy_satin_3.jpg" alt="Heavy cotton satin" loading="lazy"><figcaption><b>Heavy cotton satin</b><span>Upholstery and curtains</span></figcaption></figure>
      <figure class="rv"><img src="assets/production/cl_satin_2.jpg" alt="Cotton-linen satin" loading="lazy"><figcaption><b>Cotton-linen satin</b><span>Natural look with a soft sheen</span></figcaption></figure>
      <figure class="rv"><img src="assets/production/oxford.jpg" alt="Cotton-linen oxford" loading="lazy"><figcaption><b>Cotton-linen oxford</b><span>Fine basket texture</span></figcaption></figure>
    </div>
  </div>
</section>

<section class="band" id="finishes">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow rv">Value added</p><h2 class="rv">Finished to your design.</h2><p class="lede rv">We take our bases through to finished furnishing fabrics, in your designs and colours.</p></div>
    <div class="fin">
      <div class="rv"><b>Piece-dyed</b><span>Solid colours dyed to your standard or lab dip.</span></div>
      <div class="rv"><b>All-over printing</b><span>Digital, pigment and discharge prints on our own bases.</span></div>
      <div class="rv"><b>Embroidery</b><span>All-over and placement embroidery on our woven upholstery and drapery bases.</span></div>
      <div class="rv"><b>Dobby</b><span>Small woven patterns and textures.</span></div>
      <div class="rv"><b>Tie and dye</b><span>Hand tie-and-dye effects for statement pieces.</span></div>
      <div class="rv"><b>Yarn-dyed with vat dyes</b><span>Stripes, checks and fancy yarns with high fastness.</span></div>
    </div>
  </div>
</section>

<section class="band alt" id="sampling">
  <div class="wrap">
    <div class="sec-head center"><p class="eyebrow rv">How sampling works</p><h2 class="rv">From swatch to bulk order.</h2></div>
    <ol class="steps">
      <li class="rv"><b>Choose or send</b><span>Add qualities to your request, or send a cutting of a fabric you already buy.</span></li>
      <li class="rv"><b>We match it</b><span>Composition, construction, weight and finish matched to your standard.</span></li>
      <li class="rv"><b>Free swatches with prices</b><span>Each swatch labelled with its specification.</span></li>
      <li class="rv"><b>Yardage, trial, programme</b><span>Sample yardage, a trial order, then the full programme.</span></li>
    </ol>
    <div class="ctas center rv" style="justify-content:center"><button type="button" class="btn" data-open-req>Start a swatch request</button></div>
  </div>
</section>

<section class="band" id="quality">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow rv">Quality and testing</p><h2 class="rv">Specifications you can check.</h2></div>
    <ul class="checks">
      <li class="rv">Composition, construction, weight and width stated for every quality</li>
      <li class="rv">Martindale recommendation given once your quality is confirmed</li>
      <li class="rv">Rub, colour fastness and shrinkage reports shared on request</li>
      <li class="rv">Every swatch labelled with its full specification</li>
    </ul>
  </div>
</section>

{contact()}
</main>
''' + foot()
fab = fab.replace("<!--SEARCH-->",'<meta name="claude:search" content="Furnishing fabric catalogue of Spend Matters Solutions. Visitors search and filter woven cotton and linen qualities, open a detail view with specifications and add qualities to a swatch request, or specify a new fabric in a swatch request builder. Clean white product-page style.">')
open(R+'fabrics.html','w').write(fab)

# ---------------- PRODUCT PAGE (v8) ----------------
pdp_html = head("Fabric — Spend Matters Solutions",
 "Quality details: zoom into the weave, see colour options and the full specification, and request a free swatch.",
 "fabric.html","") + nav("fabrics") + '''
<main>
  <div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"></nav><div class="pdp" id="pdp"></div></div>
  <section class="related" id="related"><div class="wrap"><div class="shelf-head"><h2 id="related-h" style="font-size:clamp(26px,3.4vw,40px)">More like this</h2><a class="more" href="fabrics.html#collection">See the whole collection ›</a></div><div class="pgrid"></div></div></section>
''' + contact() + '</main>' + foot()
open(R+'fabric.html','w').write(pdp_html)
