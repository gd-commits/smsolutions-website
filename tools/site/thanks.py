import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from parts import *
t = head("Thank you — Spend Matters Solutions","Your request has reached the SMS team.","thanks.html","") + nav() + '''
<main class="thanks"><div class="wrap">
  <div class="tick" aria-hidden="true"></div>
  <h1 style="font-size:clamp(36px,5vw,56px)">Thank you.</h1>
  <p class="lede" style="margin:16px auto 0">Your request has reached the SMS team. We reply within one working day with swatch details, technical data and images.</p>
  <div class="ctas" style="justify-content:center"><a class="btn" href="fabrics.html#collection">Back to the collection</a><a class="more" href="index.html">Home</a></div>
</div></main>
''' + foot()
t=t.replace("<!--SEARCH-->",'<meta name="robots" content="noindex">')
open(ROOT+'thanks.html','w').write(t)
