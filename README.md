# Spend Matters Solutions — website (v7)

Static site, no build step. Clean product-catalogue design: white and grey bands,
large fabric photography, one blue for actions. No WebGL or background effects.

## Pages
- `index.html` — home: furnishing fabrics first, services band, founder, contact
- `fabrics.html` — the collection: search and filters, quality detail view,
  header request list, base programme, production photos, finishes, sampling
- `services.html` — sourcing, regions, inspection, compliance, shipment, technology

## Files
- `css/site.css` — all styles
- `js/site.js` — menus, reveal, catalogue, detail view, header request list
- `js/fabrics-data.js` — the 26 qualities (edit here to add or change fabrics;
  each needs a photo at `assets/fabrics/<code>.jpg`, 560×718)
- `assets/production/` — production photos

The header request list lives in the visitor's browser only and is sent by
opening their email app, addressed to info@smsolutions.net.in.

## Deploy
GitHub Pages from `main`, repo root. Never delete `CNAME`.
