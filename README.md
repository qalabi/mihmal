# Mihmal / مِحمل

Static storefront for bearings and belts, sold by part number and by size.
Arabic and English, USD base prices with visitor-currency conversion, cart, and a checkout page ready for the payment integration.

## Structure

- `index.html`, `catalog.html`, `product.html`, `cart.html`, `about.html`, `shipping.html`, `returns.html`, `contact.html`, `404.html`
- `assets/styles.css`, `assets/app.js`, `assets/products.js`, `assets/logo.svg`
- `build.py`, `data.py` — generator for the static pages and the product data

## Build

```
python3 build.py
```

`data.py` holds the product list: part number, brand, category, dimensions, supplier cost, currency and margin. `build.py` converts the cost to USD, applies the margin and writes `assets/products.js`.

## Deploy

Static site, no server code. Deployed on Cloudflare Pages (`mihmal.pages.dev`) by uploading the contents of `site/`.

## Notes

- No analytics, no trackers, no external scripts.
- Payment is not connected yet: the checkout page prepares an order summary on the visitor device and states that stock and the final price are confirmed before any charge.

## Payment

PayPal Smart Buttons are wired in `assets/config.js` (the only file to edit):

- `paypalClientId` — currently `sb` (public sandbox client id). Replace it with the
  live REST app Client ID to go live.
- `paypalCurrency` — USD.
- `mode` — `sandbox` shows the testing notice on the checkout page; set `live` for production copy.
- `storeEmail` / `orderWebhookUrl` — where a copy of each order should go once the store
  mailbox or a form endpoint exists.

Flow: cart -> delivery details -> PayPal -> capture -> `confirmation.html?ref=...`.
The order record (reference, items, total, PayPal transaction id, payer email) is stored
on the buyer device and POSTed to `orderWebhookUrl` when one is set.

## Guides

`articles.py` holds 15 bilingual guides; `build.py` renders `articles.html` and one
`article-<slug>.html` page per guide. Add a dict to `ARTICLES` and rebuild.

## 2026-12-26 deploy
Uploaded the Masar footer line + the shared mail block (masar-mail.js v3) via the Cloudflare dashboard (Direct Upload, Production). Snapshot of what was live before the upload is in _snapshots/2026-12-26/ with its MANIFEST. Verified live after the deploy.
