import os
ROOT=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))+'/'
import json
F=json.loads(open(ROOT+'js/fabrics-data.js').read().split('=',1)[1].rstrip().rstrip(';'))
GMIN=min(f['gsm'] for f in F if f.get('gsm')); GMAX=max(f['gsm'] for f in F if f.get('gsm')); N=len(F)
LOGO='''<svg class="mark" width="24" height="24" viewBox="0 0 26 26" aria-hidden="true"><rect x="0" y="0" width="12" height="5" rx="1.6" fill="currentColor"/><rect x="0" y="7" width="12" height="5" rx="1.6" fill="currentColor"/><rect x="14" y="0" width="5" height="12" rx="1.6" fill="#0071e3"/><rect x="21" y="0" width="5" height="12" rx="1.6" fill="#0071e3"/><rect x="0" y="14" width="5" height="12" rx="1.6" fill="currentColor"/><rect x="7" y="14" width="5" height="12" rx="1.6" fill="currentColor"/><rect x="14" y="14" width="12" height="5" rx="1.6" fill="currentColor"/><rect x="14" y="21" width="12" height="5" rx="1.6" fill="currentColor"/></svg>'''
def head(title, desc, canon, search):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#fbfbfd">
<link rel="canonical" href="https://www.smsolutions.net.in/{canon}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:url" content="https://www.smsolutions.net.in/{canon}">
<meta property="og:image" content="https://www.smsolutions.net.in/assets/production/heavy_satin.jpg">
<script>
window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}
gtag('consent','default',{{ad_storage:'denied',ad_user_data:'denied',ad_personalization:'denied',analytics_storage:'granted'}});
gtag('consent','default',{{analytics_storage:'denied',region:['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS','LI','NO','GB','CH']}});
try{{var c=localStorage.getItem('sms_consent');if(c)gtag('consent','update',{{analytics_storage:c==='yes'?'granted':'denied'}});}}catch(e){{}}
gtag('js',new Date());gtag('config','G-H9K2PVRR2Z');
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-H9K2PVRR2Z"></script>
<script src="js/analytics.js" defer></script>
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/site.css">
<!--SEARCH-->
</head>
<body>'''
def nav(cur=""):
    h = lambda p: p
    feat=''.join(f'<a href="fabric.html?q={c}"><img src="assets/fabrics/{"SMS-143" if c=="SMS-128" else c}-t.jpg" alt="" loading="lazy">{n}</a>' for c,n in [("SMS-155","Slub cotton print A"),("SMS-128","Heavyweight satin"),("SMS-149","CT302 linen")])
    on=lambda k:' class="on"' if cur==k else ''
    ddon=lambda k:' on' if cur==k else ''
    return f'''<header class="gnav">
  <div class="wrap row">
    <a class="brand" href="index.html" aria-label="Spend Matters Solutions home">{LOGO}<span class="wm"><b>SMS</b><i>Spend Matters Solutions</i></span></a>
    <nav class="menu" aria-label="Main">
      <div class="dd{ddon('fabrics')}"><button type="button" aria-haspopup="true" onclick="location.href='fabrics.html'">Fabrics</button>
        <div class="fly"><div class="wrap">
          <div class="big"><h6>Explore fabrics</h6><a href="fabrics.html#collection">The collection</a><a href="fabrics.html#programme">Base programme</a><a href="fabrics.html#production">Under production</a><a href="fabrics.html#finishes">Finished fabrics</a></div>
          <div class="sm"><h6>Work with us</h6><a href="fabrics.html#develop">Build a swatch request</a><a href="fabrics.html#sampling">How sampling works</a><a href="fabrics.html#quality">Quality and testing</a><a href="#" data-open-req>Your swatch request</a><a href="index.html#contact">Contact</a></div>
          <div><h6>Popular qualities</h6><div class="feat">{feat}</div></div>
        </div></div>
      </div>
      <div class="dd{ddon('services')}"><button type="button" aria-haspopup="true" onclick="location.href='services.html'">Services</button>
        <div class="fly"><div class="wrap">
          <div class="big"><h6>Sourcing and technology</h6><a href="services.html#sourcing">Sourcing</a><a href="services.html#inspection">Quality and inspection</a><a href="services.html#compliance">Compliance</a><a href="services.html#technology">Technology</a></div>
          <div class="sm"><h6>More</h6><a href="services.html#shipment">Shipment visibility</a><a href="services.html#regions">Sourcing regions</a><a href="services.html#process">How we work</a></div>
          <div class="sm"><h6>Company</h6><a href="index.html#about">About</a><a href="index.html#about">Our team</a><a href="index.html#contact">Contact</a></div>
        </div></div>
      </div>
      <a href="index.html#about"{on('about')}>About</a>
      <a href="index.html#contact">Contact</a>
    </nav>
    <div class="nav-r">
      <button type="button" class="bagbtn" aria-label="Open your swatch request"><svg width="16" height="16" viewBox="0 0 24 24" fill="none"><path d="M6 7h12l-1 13H7L6 7Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M9 7a3 3 0 0 1 6 0" stroke="currentColor" stroke-width="1.8"/></svg><span>Request</span><b>0</b></button>
      <button type="button" class="burger" aria-label="Menu" aria-expanded="false"><svg width="20" height="20" viewBox="0 0 24 24" fill="none"><path d="M4 8h16M4 16h16" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg></button>
    </div>
  </div>
</header>
<div class="mpanel">
  <h6>Fabrics</h6>
  <a href="fabrics.html#collection">The collection</a>
  <a class="s" href="fabrics.html#programme">Base programme</a>
  <a class="s" href="fabrics.html#production">Under production</a>
  <a class="s" href="fabrics.html#finishes">Finished fabrics</a>
  <a class="s" href="fabrics.html#develop">Build a swatch request</a>
  <a class="s" href="fabrics.html#sampling">How sampling works</a>
  <h6>Services</h6>
  <a href="services.html">Sourcing &amp; technology</a>
  <a class="s" href="services.html#inspection">Quality and inspection</a>
  <a class="s" href="services.html#compliance">Compliance</a>
  <a class="s" href="services.html#technology">Technology</a>
  <h6>Company</h6>
  <a href="index.html#about">About</a>
  <a href="index.html#about">Our team</a>
  <a href="index.html#contact">Contact</a>
</div>'''
def contact():
    return '''<section class="band contact" id="contact">
  <div class="wrap">
    <div class="sec-head center"><p class="eyebrow rv">Contact</p>
      <h2 class="rv">Tell us what you buy.<br>We will send swatches.</h2>
      <p class="lede rv">Name a quality from the collection, or describe a fabric you would like developed. Gurudevan, our founder, reads every request himself.</p>
      <div class="ctas rv"><a class="btn" href="fabrics.html#develop">Send a request to the SMS team</a><a class="more" href="mailto:gd@smsolutions.net.in?cc=info@smsolutions.net.in&amp;subject=Fabric%20enquiry">Or email gd@smsolutions.net.in</a></div>
    </div>
    <div class="ents">
      <div class="ent rv"><span class="tag">Your team</span><h3>Spend Matters Solutions</h3><p>More than 50 people work on our programmes, led by five specialists in sourcing, weaving, processing and finishing, printing and embroidery. They handle your follow-ups, development, production and quality.</p>
        <dl><div><dt>Founder</dt><dd>Gurudevan</dd></div><div><dt>Email</dt><dd><a href="mailto:gd@smsolutions.net.in">gd@smsolutions.net.in</a></dd></div><div><dt>General</dt><dd><a href="mailto:info@smsolutions.net.in">info@smsolutions.net.in</a></dd></div><div><dt>Phone</dt><dd><a href="tel:+919900828663">+91 99008 28663</a></dd></div></dl></div>
      <div class="ent rv"><span class="tag">How we work</span><h3>One point of contact</h3><p>From the first swatch to the last shipment, the same people answer your emails.</p>
        <dl><div><dt>Development</dt><dd>New qualities, lab dips, strike-offs</dd></div><div><dt>Quality</dt><dd>AQL 4.0 inspection, SGS / Intertek on request</dd></div></dl></div>
    </div>
  </div>
</section>'''
def foot():
    return '''<footer class="foot">
  <div class="wrap">
    <div class="cols">
      <div><h6>Fabrics</h6><a href="fabrics.html#collection">The collection</a><a href="fabrics.html#programme">Base programme</a><a href="fabrics.html#production">Under production</a><a href="fabrics.html#finishes">Finished fabrics</a><a href="fabrics.html#develop">Swatch request</a><a href="fabrics.html#sampling">How sampling works</a></div>
      <div><h6>Services</h6><a href="services.html#sourcing">Sourcing</a><a href="services.html#inspection">Quality and inspection</a><a href="services.html#compliance">Compliance</a><a href="services.html#shipment">Shipment visibility</a><a href="services.html#technology">Technology</a></div>
      <div><h6>Company</h6><a href="index.html#about">About</a><a href="index.html#about">Our team</a><a href="index.html#contact">Contact</a><a href="mailto:gd@smsolutions.net.in">gd@smsolutions.net.in</a><a href="mailto:info@smsolutions.net.in">info@smsolutions.net.in</a></div>
    </div>
    <div class="base"><span>© 2026 Spend Matters Solutions · Sister concern: Creative Tex</span><span>Woven furnishing fabrics · Textile sourcing · Quality · Technology</span></div>
  </div>
</footer>
<div class="scrim"></div>
<div class="modal" role="dialog" aria-modal="true" aria-label="Quality details">
  <button type="button" class="x" data-close aria-label="Close">×</button>
  <div class="in">
    <div class="pic"><img src="" alt=""></div>
    <div class="tx">
      <span class="eyebrow cd" style="font-size:14px;margin:0"></span>
      <h3></h3>
      <p class="use" style="color:var(--mute)"></p>
      <dl></dl>
      <div class="row"><button type="button" class="btn" data-add="">Add to request</button><button type="button" class="more" data-open-req>View request</button>
        <div class="nav2"><button type="button" class="prev" aria-label="Previous quality">‹</button><button type="button" class="next" aria-label="Next quality">›</button></div></div>
    </div>
  </div>
</div>
<aside class="drawer" aria-label="Your swatch request">
  <header><button type="button" class="x" data-close aria-label="Close">×</button><h3>Your swatch request</h3><p>Swatches are free. Choose what you need with them.</p></header>
  <div class="list"></div>
  <div class="needs"><h6>With each quality, send me</h6>
    <label><input type="checkbox" id="nd-swatch" value="Physical swatch / header" checked> Physical swatch or header</label>
    <label><input type="checkbox" id="nd-tds" value="Technical data sheet" checked> Technical data sheet</label>
    <label><input type="checkbox" id="nd-img" value="High-resolution images" checked> High-resolution images</label>
    <label><input type="checkbox" id="nd-price" value="Price (FOB)"> Price (FOB)</label>
  </div>
  <form class="rq" id="rq" action="https://splitforms.com/api/submit" method="POST">
    <input type="hidden" name="access_key" value="8bb7e21434dc454dbd7c78b614f60ea8">
    <input type="hidden" name="subject" id="rq-subject" value="Swatch request from the website">
    <input type="hidden" name="from_name" value="SMS website">
    <input type="hidden" name="replyto" id="rq-replyto" value="">
    <input type="hidden" name="redirect" value="https://www.smsolutions.net.in/thanks.html">
    <input type="text" name="botcheck" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
    <input type="hidden" name="Qualities" id="rq-q">
    <input type="hidden" name="Send me" id="rq-n">
    <div class="rq-f">
      <input id="rq-name" name="Name" placeholder="Name *" autocomplete="name" required>
      <input id="rq-company" name="Company" placeholder="Company *" autocomplete="organization" required>
      <input id="rq-email" name="email" type="email" placeholder="Email *" autocomplete="email" required>
      <input id="rq-country" name="Country" placeholder="Country" autocomplete="country-name">
      <textarea id="rq-addr" name="Courier address" rows="2" placeholder="Courier address for the swatches"></textarea>
    </div>
    <p class="err" id="rq-err" role="alert"></p>
    <button type="submit" class="btn">Send to SMS team</button>
    <p class="hint">Sent straight to the SMS team. Prefer email? <a class="send" href="mailto:gd@smsolutions.net.in">Use your email app</a> · <button type="button" class="linkbtn" data-copy>Copy list</button></p>
  </form>
</aside>
<div class="toast" role="status" aria-live="polite"></div>
<script src="js/fabrics-data.js"></script>
<script src="js/site.js"></script>
</body>
</html>'''
