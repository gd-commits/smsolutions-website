import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from parts import *
from parts import ROOT as R
def tags(*t): return '<div class="tags">'+''.join(f'<em>{x}</em>' for x in t)+'</div>'
s = head("Sourcing, Inspection, Compliance & Technology — Spend Matters Solutions",
 "Textile and apparel sourcing across India, Bangladesh and China, independent inspection to your AQL, compliance and traceability, shipment visibility and department-specific AI built around the way your team works.",
 "services.html","") + nav("services") + f'''
<div class="snav"><div class="wrap row"><strong>Services</strong>
  <nav aria-label="Services sections"><a href="#sourcing">Sourcing</a><a href="#regions">Regions</a><a href="#inspection">Inspection</a><a href="#compliance">Compliance</a><a href="#shipment">Shipment</a><a href="#technology">Technology</a><a href="#process">How we work</a></nav>
  <a class="btn small" href="mailto:info@smsolutions.net.in?subject=Services%20enquiry">Talk to us</a></div></div>
<main>
<section class="hero" style="padding-bottom:clamp(56px,8vw,96px)">
  <div class="wrap">
    <p class="eyebrow rv">Sourcing and technology services</p>
    <h1 class="rv">Your supply chain,<br>run the way you work.</h1>
    <p class="lede rv">Twenty years inside textile and apparel. Factory sourcing, independent inspection, compliance, shipment visibility and department-specific technology — taken one at a time or together, built around your operation instead of replacing it.</p>
    <div class="ctas rv"><a class="btn" href="mailto:info@smsolutions.net.in?subject=Services%20enquiry">Discuss your requirement</a><a class="more" href="#process">How we work</a></div>
  </div>
</section>

<section class="band alt" id="sourcing">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow rv">Global sourcing</p><h2 class="rv">Sourcing without guesswork.</h2>
      <p class="lede rv">Finding a factory is the easy part. The work is knowing which factory can hold your price, quality and delivery at the same time — and staying on it after the order is placed.</p></div>
    <ol class="steps">
      <li class="rv"><b>Understand the requirement</b><span>Product, construction, fabric, target FOB, quantity, delivery, quality level and compliance.</span></li>
      <li class="rv"><b>Choose the region</b><span>Capable factories compared on price, capability, capacity, lead time and reliability.</span></li>
      <li class="rv"><b>Qualify the factory</b><span>History, audits, social compliance, real capacity and quality systems, recorded.</span></li>
      <li class="rv"><b>Negotiate across regions</b><span>FOB, MOQ, material and making cost, lead time and terms on one sheet.</span></li>
      <li class="rv"><b>Develop and follow up</b><span>Sampling, approvals, production, quality and shipment, with the status visible to you.</span></li>
    </ol>
  </div>
</section>

<section class="band" id="regions">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow rv">The network</p><h2 class="rv">Wherever the product makes sense.</h2>
      <p class="lede rv">The region follows your product, price, quantity, quality, compliance and delivery date — not where we happen to have an office.</p></div>
    <div class="regions">
      <div class="rv"><b>India · head office</b><span>Knitwear, home textiles and wovens, with strength in small and mid-size programmes and organic and recycled cotton. Our own team on the ground, and our own weaving.</span>{tags("Knits","Home textiles","Wovens","Organic cotton")}</div>
      <div class="rv"><b>Bangladesh</b><span>Repeat and high-volume programmes in wovens, outerwear, denim and basic knits.</span>{tags("Wovens","Outerwear","Denim","Volume knits")}</div>
      <div class="rv"><b>China</b><span>Technical fabric, performance wear, complex finishing, trims and hardgoods.</span>{tags("Performance","Fabric development","Trims","Hardgoods")}</div>
    </div>
    <p class="note">These are our primary regions, not a boundary. Where a product points elsewhere, we qualify the supply base there to the same standard first.</p>
  </div>
</section>

<section class="band alt" id="inspection">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow rv">Quality and inspection</p><h2 class="rv">Independent inspection, to your standard.</h2>
      <p class="lede rv">Our inspection team works to your specification, your checkpoints and your acceptance level, and reports to you, not to the factory.</p></div>
    <div class="cols3">
      <div class="rv"><b>Pre-production</b><span>Expectations, specifications and critical points agreed with you and the factory before machines run.</span></div>
      <div class="rv"><b>Fabric and base material</b><span>Material checked where a problem can still be corrected, against the approved standard.</span></div>
      <div class="rv"><b>Inline, midline and final</b><span>Inspections at AQL 1.5, 2.0, 4.0 or the level you specify, with structured reports.</span></div>
    </div>
  </div>
</section>

<section class="band" id="compliance">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow rv">Compliance and traceability</p><h2 class="rv">A workflow, not a folder.</h2>
      <p class="lede rv">Most compliance failures are a certificate that expired quietly, an audit finding nobody closed, or a document that could not be produced on the day it was asked for.</p></div>
    <div class="cols3">
      <div class="rv"><b>Audits and certification</b><span>The frameworks your customers ask for, tracked per supplier with status and validity.</span>{tags("BSCI","Sedex","OEKO-TEX","Customer-specific")}</div>
      <div class="rv"><b>Findings to closure</b><span>Corrective actions assigned, chased and closed, with evidence on the supplier record.</span></div>
      <div class="rv"><b>Documents that hold up</b><span>Supplier history and order documentation, organised so it can be produced when asked, with expiry alerts.</span></div>
    </div>
  </div>
</section>

<section class="band" id="shipment">
  <div class="wrap split">
    <div><p class="eyebrow rv">Shipment visibility</p><h2 class="rv">Stay ahead of the ETA.</h2>
      <p class="lede rv" style="margin-top:14px">Most delivery surprises are visible days before anyone notices — a booking that slipped, a vessel that changed, an ETA that moved. We follow them so your team hears the day it happens.</p></div>
    <div>
      <div class="rail rv"><span>Booking</span><span>Forwarder</span><span>Container</span><span>Vessel</span><span>Port</span><span>Transit</span><span>ETA</span><span>Delivery</span></div>
      <p class="note rv">Vessel and container tracking uses third-party services, and its accuracy depends on those sources. Alerts support your team's decisions; they are not a guarantee of carrier performance.</p>
    </div>
  </div>
</section>

<section class="band alt" id="technology">
  <div class="wrap">
    <div class="sec-head"><p class="eyebrow rv">Technology</p><h2 class="rv">AI for your department.<br>Not another platform.</h2>
      <p class="lede rv">We build around the systems, files and habits your team already has — Outlook, Teams, WhatsApp, Excel, PDF reports, compliance portals and your ERP. Start with one department. Add another when it earns its place.</p></div>
    <div class="cols3">
      <div class="rv"><b>Sourcing</b><span>Supplier comparison, price history across regions and seasons, negotiation records.</span></div>
      <div class="rv"><b>Merchandising</b><span>Order details pulled from email and tech packs, sample follow-up, critical-date warnings.</span></div>
      <div class="rv"><b>Quality</b><span>Inspection reports read and summarised, defect trends by factory and style.</span></div>
      <div class="rv"><b>Compliance</b><span>Audit tracking, certificate expiry and customer-specific requirements.</span></div>
      <div class="rv"><b>Testing</b><span>PDF test reports read, results extracted and checked against your requirement.</span></div>
      <div class="rv"><b>Logistics</b><span>Shipment follow-up, ETA monitoring and exception alerts.</span></div>
    </div>
    <div class="split" style="margin-top:12px">
      <div class="regions"><div class="rv" style="background:#fff"><b>Your environment</b><span>Deployed on your infrastructure, working with your existing systems and access rules.</span></div></div>
      <div class="regions"><div class="rv" style="background:#fff"><b>Our environment</b><span>Use the Spend Matters application. Nothing to install; reports and alerts pushed back into your systems.</span></div></div>
    </div>
    <p class="note">Integrations depend on the access your IT team approves. Arrangements are agreed case by case.</p>
  </div>
</section>

<section class="band" id="process">
  <div class="wrap">
    <div class="sec-head center"><p class="eyebrow rv">How we work</p><h2 class="rv">Start with the problem.</h2></div>
    <ol class="steps">
      <li class="rv"><b>Tell us the problem</b><span>A sourcing need, a quality issue, a compliance gap or a department losing its week.</span></li>
      <li class="rv"><b>We study the workflow</b><span>Which systems you use, where information stops and where the time goes.</span></li>
      <li class="rv"><b>We design the solution</b><span>The right mix of sourcing, inspection and technology, and what is not worth doing.</span></li>
      <li class="rv"><b>Implement and improve</b><span>Scope agreed before work starts, then adjusted as your business moves.</span></li>
    </ol>
  </div>
</section>

<section class="band alt contact" id="contact">
  <div class="wrap center">
    <h2 class="rv">Tell us what is slowing your team down.</h2>
    <p class="lede rv" style="margin-top:16px">A sourcing partner, independent inspection, compliance visibility or a custom workflow — start with the problem and we will help define the solution.</p>
    <div class="ctas rv"><a class="btn" href="mailto:info@smsolutions.net.in?subject=Services%20enquiry">Start a conversation</a></div>
    <span class="mail rv">info@smsolutions.net.in</span>
  </div>
</section>
</main>
''' + foot()
s = s.replace("<!--SEARCH-->",'<meta name="claude:search" content="Services page of Spend Matters Solutions: textile sourcing, independent inspection, compliance tracking, shipment visibility and department-specific AI for textile companies. Clean white and grey sections with step cards and a sticky section menu.">')
open(R+'services.html','w').write(s)
