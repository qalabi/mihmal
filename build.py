# -*- coding: utf-8 -*-
import json, math, os, sys
sys.path.insert(0, "/downloads/mihmal")
from data import PRODUCTS, FX
from articles import ARTICLES

OUT = "/downloads/mihmal/site"
os.makedirs(OUT + "/assets", exist_ok=True)
os.makedirs("/downloads/mihmal/internal", exist_ok=True)

RATES = {"USD":1,"EUR":0.9334,"GBP":0.7825,"AED":3.6725,"SAR":3.75,"QAR":3.64,"KWD":0.3118,
         "BHD":0.376,"OMR":0.3845,"JOD":0.709,"TRY":51.3874,"MYR":4.1822,"IDR":18456.3515,
         "AUD":1.5535,"CAD":1.4437,"SGD":1.3019,"INR":92.3905}

def retail(cost, cur, markup):
    usd = cost * FX[cur]
    p = usd * (1 + markup)
    return round(math.ceil(p*10)/10 - 0.01, 2)

items = []
rows = []
for (sku, brand, cat, ar, en, dims, cost, cur, mk, src, sup) in PRODUCTS:
    price = retail(cost, cur, mk)
    items.append({"sku":sku,"brand":brand,"cat":cat,"ar":ar,"en":en,"dims":dims,"price":price})
    rows.append([sku,brand,cat,dims,f"{cost} {cur}",f"{price} USD",sup,src])

with open(OUT+"/assets/products.js","w",encoding="utf-8") as f:
    f.write("window.MIHMAL_RATES="+json.dumps(RATES,ensure_ascii=False)+";\n")
    f.write("window.MIHMAL_PRODUCTS="+json.dumps(items,ensure_ascii=False,indent=1)+";\n")

with open("/downloads/mihmal/internal/costs.csv","w",encoding="utf-8") as f:
    f.write("sku,brand,cat,dims,cost,retail,supplier,source\n")
    for r in rows:
        f.write(",".join('"'+str(x).replace('"','""')+'"' for x in r)+"\n")

BEARINGS = [i for i in items if i["cat"]=="bearing"]
BELTS = [i for i in items if i["cat"]=="belt"]

def T(ar, en, cls=""):
    return f'<span class="i-ar {cls}">{ar}</span><span class="i-en {cls}">{en}</span>'

NAV = [
    ("index.html", "الرئيسية", "Home"),
    ("catalog.html?cat=bearing", "البيللي", "Bearings"),
    ("catalog.html?cat=belt", "السيور", "Belts"),
    ("articles.html", "المقالات", "Guides"),
    ("shipping.html", "الشحن", "Shipping"),
    ("returns.html", "الإرجاع", "Returns"),
    ("about.html", "من نحن", "About"),
]

def head(title_ar, title_en, desc_ar, desc_en, page):
    return f'''<!doctype html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_ar} · {title_en}</title>
<meta name="description" content="{desc_ar}">
<link rel="icon" href="assets/logo.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/styles.css">
</head>
<body data-page="{page}">
<header class="site-head">
  <div class="wrap head-in">
    <a class="brand" href="index.html" aria-label="Mihmal">
      <img src="assets/logo.svg" alt="" width="34" height="34">
      <span class="brand-txt"><b>مِحمل</b><i>MIHMAL</i></span>
    </a>
    <nav class="nav">
      {''.join(f'<a href="{u}">{T(a,b)}</a>' for u,a,b in NAV)}
    </nav>
    <div class="head-tools">
      <button class="lang-btn" id="langBtn" type="button" aria-label="Language">EN</button>
      <a class="cart-btn" href="cart.html"><svg class="cart-ico" viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path d="M3 4h2l2.4 10.2a2 2 0 0 0 2 1.6h7.2a2 2 0 0 0 2-1.6L20 8H6" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/><circle cx="10" cy="19.5" r="1.4" fill="currentColor"/><circle cx="17" cy="19.5" r="1.4" fill="currentColor"/></svg> {T("السلة","Cart")} <span class="cart-count" id="cartCount">0</span></a>
    </div>
  </div>
</header>
<main>
'''

FOOT = f'''</main>
<footer class="site-foot">
  <div class="wrap foot-in">
    <div class="foot-brand">
      <img src="assets/logo.svg" alt="" width="28" height="28">
      <div>
        <b>{T("مِحمل","MIHMAL")}</b>
        <p>{T("بيللي وسيور بأرقام قطع أصلية، تُشحن من مخازن أوروبا إلى أي مكان في العالم.","Bearings and belts with genuine part numbers, shipped from European warehouses worldwide.")}</p>
      </div>
    </div>
    <div class="foot-cols">
      <div><h4>{T("المتجر","Shop")}</h4>
        <a href="catalog.html?cat=bearing">{T("البيللي","Bearings")}</a>
        <a href="catalog.html?cat=belt">{T("السيور","Belts")}</a>
        <a href="catalog.html">{T("كل المنتجات","All products")}</a>
      </div>
      <div><h4>{T("المساعدة","Help")}</h4>
        <a href="shipping.html">{T("الشحن والجمرك","Shipping &amp; customs")}</a>
        <a href="returns.html">{T("الإرجاع","Returns")}</a>
        <a href="articles.html">{T("مقالات","Guides")}</a>
        <a href="contact.html">{T("تواصل","Contact")}</a>
      </div>
      <div><h4>{T("الشركة","Company")}</h4>
        <a href="about.html">{T("من نحن","About")}</a>
        <a href="shipping.html">{T("الأسعار والعملات","Prices &amp; currencies")}</a>
      </div>
    </div>
  </div>
  <div class="wrap foot-base">
    <span>{T("© 2026 مِحمل. كل الحقوق محفوظة.","© 2026 Mihmal. All rights reserved.")}</span>
    <span>{T("الأسعار بالدولار وتتحول لعملتك بسعر اليوم.","Prices are in USD and convert to your currency at today's rate.")}</span>
  </div>
</footer>
<script src="assets/config.js"></script>
<script src="assets/products.js"></script>
<script src="assets/app.js"></script>
</body>
</html>
'''

def card(i):
    return f'''<article class="card">
  <a class="card-img" href="product.html?sku={i["sku"]}" data-icon-cat="{i["cat"]}" data-icon-brand="{i["brand"]}" data-icon-sku="{i["sku"]}" data-icon-size="96"></a>
  <div class="card-body">
    <div class="card-top"><span class="brandtag">{i["brand"] if i["brand"]!="—" else T("ماركة أصلية","Genuine")}</span><span class="dims" dir="ltr">{i["dims"]}</span></div>
    <a class="card-name" dir="ltr" href="product.html?sku={i["sku"]}">{i["sku"]}</a>
    <p class="card-type">{T(i["ar"], i["en"])}</p>
    <div class="card-buy"><span class="price" dir="ltr" data-usd="{i["price"]}">${i["price"]:.2f}</span>
      <button class="btn btn-sm add" data-sku="{i["sku"]}">{T("أضف للسلة","Add")}</button></div>
  </div>
</article>'''

def icon(cat):
    if cat == "bearing":
        balls = "".join(f'<circle cx="{50+26*math.cos(math.radians(a)):.1f}" cy="{50+26*math.sin(math.radians(a)):.1f}" r="5.4" fill="#c98a3c"/>' for a in range(0,360,45))
        return f'<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="40" fill="none" stroke="#2b2f36" stroke-width="9"/><circle cx="50" cy="50" r="20" fill="none" stroke="#2b2f36" stroke-width="7"/>{balls}</svg>'
    return '<svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="30" cy="50" r="13" fill="none" stroke="#2b2f36" stroke-width="7"/><circle cx="70" cy="50" r="13" fill="none" stroke="#2b2f36" stroke-width="7"/><path d="M30 24h40M30 76h40" stroke="#c98a3c" stroke-width="7" stroke-linecap="round"/></svg>'

# ---------- home ----------
pop = [i for i in items if i["sku"] in ("6205-2RSH","6204-2RSH","6203-2RSH","6305-2RS1","B60","SPZ 1000")]
home = head("مِحمل — بيللي وسيور بأرقام قطع أصلية","Mihmal — Bearings &amp; belts by part number",
            "ابحث برقم القطعة أو بالمقاس واطلب بيللي وسيور أصلية تُشحن من أوروبا إلى العالم.",
            "Search by part number or size and order genuine bearings and belts shipped from Europe.", "home")
home += f'''
<section class="hero">
  <div class="wrap">
    <h1>{T("قطع الغيار تُشترى بالرقم، لا بالاسم.","Parts are bought by number, not by name.")}</h1>
    <p class="lede">{T("ابحث برقم القطعة أو بالمقاس (قطر داخلي × خارجي × عرض)، واطلب بيللي وسيور من ماركات أصلية تُشحن من مخازن أوروبا إلى أي مكان في العالم.",
      "Search by part number or by size (bore × OD × width) and order genuine bearings and belts shipped from European warehouses worldwide.")}</p>
    <form class="search" id="heroSearch" action="catalog.html" method="get" role="search">
      <input type="search" name="q" id="heroQ" autocomplete="off"
        placeholder="رقم القطعة أو المقاس — مثال: 6205-2RS أو 25×52×15"
        data-ph-ar="رقم القطعة أو المقاس — مثال: 6205-2RS أو 25×52×15"
        data-ph-en="Part number or size — e.g. 6205-2RS or 25×52×15"
        aria-label="بحث">
      <button class="btn" type="submit">{T("ابحث","Search")}</button>
    </form>
    <div class="chips">
      <span class="chips-lbl">{T("جرّب:","Try:")}</span>
      <a href="catalog.html?q=6205-2RSH">6205-2RSH</a>
      <a href="catalog.html?q=6204-2RSH">6204-2RSH</a>
      <a href="catalog.html?q=6305">6305-2RS1</a>
      <a href="catalog.html?q=B60">B60</a>
      <a href="catalog.html?q=SPZ%201000">SPZ 1000</a>
      <a href="catalog.html?q=30205">30205</a>
    </div>
  </div>
</section>

<section class="wrap cats">
  <a class="cat-card" href="catalog.html?cat=bearing">
    {icon("bearing")}
    <div><h3>{T("البيللي","Bearings")}</h3><p>{T("كرة، أسطوانية، مخروطية، وحدات محامل — بأرقام SKF وNSK","Ball, spherical, tapered and housed units — SKF and NSK part numbers")}</p></div>
    <span class="cat-n">{len(BEARINGS)}</span>
  </a>
  <a class="cat-card" href="catalog.html?cat=belt">
    {icon("belt")}
    <div><h3>{T("السيور","Belts")}</h3><p>{T("سيور V، مسننة، وHTD — Gates وOptibelt","V-belts, cogged and HTD — Gates and Optibelt")}</p></div>
    <span class="cat-n">{len(BELTS)}</span>
  </a>
</section>

<section class="wrap block">
  <div class="block-head"><h2>{T("الأكثر طلباً","Most ordered")}</h2><a href="catalog.html">{T("الكتالوج كامل","Full catalogue")} <span class="i-ar">←</span><span class="i-en">→</span></a></div>
  <div class="grid">{''.join(card(i) for i in pop)}</div>
</section>

<section class="wrap block">
  <div class="block-head"><h2>{T("ليه مِحمل","Why Mihmal")}</h2></div>
  <div class="props">
    <div class="prop"><b>{T("أرقام قطع أصلية","Genuine part numbers")}</b><p>{T("كل قطعة بماركتها ورقمها الأصلي. مفيش بدائل مجهولة المصدر.","Every item carries its brand and original part number. No unbranded substitutes.")}</p></div>
    <div class="prop"><b>{T("بحث بالمقاس","Search by size")}</b><p>{T("لو الرقم مش معاك، ابحث بالمقاس وهتلاقي المكافئ.","If you don't have the number, search by size and find the equivalent.")}</p></div>
    <div class="prop"><b>{T("شحن من أوروبا","Shipped from Europe")}</b><p>{T("بنشحن من مخازن موردينا في إيطاليا وفرنسا وبولندا، بتتبع على الإيميل.","We ship from our suppliers' warehouses in Italy, France and Poland, with tracking.")}</p></div>
    <div class="prop"><b>{T("الأسعار بعملتك","Prices in your currency")}</b><p>{T("السعر بالدولار ويتحول لعملتك بسعر اليوم من مبدّل العملة في الأعلى.","Prices are in USD and convert to your currency at today's rate.")}</p></div>
  </div>
</section>

<section class="wrap block">
  <div class="block-head"><h2>{T("كيف بيتم الطلب","How ordering works")}</h2></div>
  <ol class="steps">
    <li><b>{T("ابحث","Search")}</b><span>{T("برقم القطعة أو بالمقاس.","By part number or size.")}</span></li>
    <li><b>{T("أكد الطلب","Confirm")}</b><span>{T("ضيفه للسلة واكتب بيانات التوصيل.","Add to cart and enter delivery details.")}</span></li>
    <li><b>{T("نتأكد المخزون","We confirm stock")}</b><span>{T("بنأكد التوفر والسعر النهائي مع الشحن قبل التحصيل.","We confirm availability and final shipping cost before you pay.")}</span></li>
    <li><b>{T("يشحن من أوروبا","It ships")}</b><span>{T("بتتبع، والجمرك على المستلم.","With tracking; duties are payable by the recipient.")}</span></li>
  </ol>
</section>
'''
home += FOOT
open(OUT+"/index.html","w",encoding="utf-8").write(home)

# ---------- catalog ----------
cat = head("الكتالوج — مِحمل","Catalogue — Mihmal","كل البيللي والسيور المتاحة، بالبحث برقم القطعة أو المقاس.","All bearings and belts, searchable by part number or size.","catalog")
cat += f'''
<section class="wrap page-head">
  <h1>{T("الكتالوج","Catalogue")}</h1>
  <p class="muted">{T("الأسعار سعر البيع بالدولار وتتحول لعملتك. المخزون بيتأكد قبل التحصيل.","Prices are retail in USD and convert to your currency. Stock is confirmed before payment.")}</p>
</section>
<section class="wrap filters">
  <input type="search" id="catQ" placeholder="رقم القطعة أو المقاس" data-ph-ar="رقم القطعة أو المقاس" data-ph-en="Part number or size" aria-label="بحث">
  <select id="catCat" aria-label="التصنيف">
    <option value="" data-ar="كل التصنيفات" data-en="All categories">كل التصنيفات</option>
    <option value="bearing" data-ar="بيللي" data-en="Bearings">بيللي</option>
    <option value="belt" data-ar="سيور" data-en="Belts">سيور</option>
  </select>
  <select id="catBrand" aria-label="الماركة">
    <option value="" data-ar="كل الماركات" data-en="All brands">كل الماركات</option>
    <option>SKF</option><option>NSK</option><option>Gates</option><option>Optibelt</option>
  </select>
  <span class="res-count" id="resCount"></span>
</section>
<section class="wrap"><div class="grid" id="catalogGrid"></div><p class="empty" id="emptyMsg" hidden>{T("مفيش نتائج مطابقة. جرّب رقم القطعة بدون مسافات، أو ابحث بالمقاس.","No matches. Try the part number without spaces, or search by size.")}</p></section>
'''
cat += FOOT
open(OUT+"/catalog.html","w",encoding="utf-8").write(cat)

# ---------- product ----------
prod = head("المنتج — مِحمل","Product — Mihmal","تفاصيل القطعة، المقاسات، والسعر.","Part details, dimensions and price.","product")
prod += f'''
<section class="wrap product" id="productWrap">
  <p class="crumbs"><a href="catalog.html">{T("الكتالوج","Catalogue")}</a> / <span id="crumbSku"></span></p>
  <div class="product-grid">
    <div class="product-img" id="pImg"></div>
    <div class="product-info">
      <span class="brandtag" id="pBrand"></span>
      <h1 id="pSku"></h1>
      <p class="muted" id="pType"></p>
      <div class="price-row"><span class="price-lg" id="pPrice"></span><span class="muted" id="pAlt"></span></div>
      <table class="specs">
        <tr><th>{T("الماركة","Brand")}</th><td id="sBrand"></td></tr>
        <tr><th>{T("رقم القطعة","Part number")}</th><td id="sSku"></td></tr>
        <tr><th>{T("النوع","Type")}</th><td id="sType"></td></tr>
        <tr><th>{T("المقاسات (مم)","Dimensions (mm)")}</th><td id="sDims"></td></tr>
        <tr><th>{T("الحالة","Condition")}</th><td>{T("جديد — أصلي في علبته","New — genuine, boxed")}</td></tr>
        <tr><th>{T("الشحن","Shipping")}</th><td>{T("من أوروبا. ٣–٧ أيام عمل داخل أوروبا، ٥–١٢ يوم لبقية العالم.","From Europe. 3–7 business days in Europe, 5–12 elsewhere.")}</td></tr>
      </table>
      <div class="buy-row">
        <div class="qty"><button type="button" class="qminus">−</button><input id="qty" type="number" value="1" min="1" max="99" aria-label="الكمية"><button type="button" class="qplus">+</button></div>
        <button class="btn" id="addBtn">{T("أضف للسلة","Add to cart")}</button>
        <a class="btn btn-ghost" href="cart.html">{T("السلة","Cart")}</a>
      </div>
      <p class="note">{T("المخزون والسعر النهائي مع الشحن بيتأكدوا قبل التحصيل. لو القطعة مش متوفرة أو السعر اتغير، بنبلغك قبل أي دفع.","Stock and the final price including shipping are confirmed before payment. If the part is unavailable or the price has changed, we tell you before any charge.")}</p>
      <p class="note">{T("مش لاقي رقمك؟ ابحث بالمقاس — القطع المكافئة بتتشابه في المقاسات.","Part number missing? Search by size — equivalents share the same dimensions.")}</p>
    </div>
  </div>
</section>
'''
prod += FOOT
open(OUT+"/product.html","w",encoding="utf-8").write(prod)

# ---------- cart / checkout ----------
cartp = head("السلة والطلب — مِحمل","Cart &amp; checkout — Mihmal","راجع طلبك وبيانات التوصيل.","Review your order and delivery details.","cart")
cartp += f'''
<section class="wrap page-head"><h1>{T("السلة","Cart")}</h1></section>
<section class="wrap cart-grid">
  <div class="cart-main">
    <div id="cartItems"></div>
    <p class="empty" id="cartEmpty" hidden>{T("السلة فاضية.","Your cart is empty.")} <a href="catalog.html">{T("اتفرج على الكتالوج","Browse the catalogue")}</a>.</p>
    <form id="orderForm" class="order-form" autocomplete="on">
      <h2>{T("بيانات التوصيل","Delivery details")}</h2>
      <div class="two">
        <label>{T("الاسم","Full name")}<input name="name" required></label>
        <label>{T("الإيميل","Email")}<input name="email" type="email" required></label>
      </div>
      <div class="two">
        <label>{T("البلد","Country")}<input name="country" required></label>
        <label>{T("المدينة","City")}<input name="city" required></label>
      </div>
      <label>{T("العنوان","Address")}<input name="address" required></label>
      <div class="two">
        <label>{T("الرمز البريدي","Postal code")}<input name="zip"></label>
        <label>{T("رقم للتواصل (اختياري)","Phone (optional)")}<input name="phone"></label>
      </div>
      <label>{T("ملاحظات","Notes")}<textarea name="notes" rows="3" placeholder="أي تفاصيل عن القطعة أو التوصيل" data-ph-ar="أي تفاصيل عن القطعة أو التوصيل" data-ph-en="Anything about the part or delivery"></textarea></label>
    </form>
  </div>
  <aside class="cart-side">
    <h2>{T("الملخص","Summary")}</h2>
    <div class="sum-row"><span>{T("الإجمالي الفرعي","Subtotal")}</span><b id="subTotal">$0.00</b></div>
    <div class="sum-row"><span>{T("الشحن","Shipping")}</span><span class="muted">{T("يُحسب بعد تأكيد المخزون","Calculated after stock confirmation")}</span></div>
    <div class="sum-row"><span>{T("الجمرك","Customs")}</span><span class="muted">{T("على المستلم","Paid by recipient")}</span></div>
    <div class="sum-row total"><span>{T("الإجمالي","Total")}</span><b id="grandTotal">$0.00</b></div>
    <div class="pay-box">
      <h3>{T("الدفع","Payment")}</h3>
      <p class="notice">{T("الدفع هيتفتح قريب. الأزرار اللي تحت للتجربة بس ومش بتخصم فلوس. لو محتاج تعرف السعر النهائي مع الشحن دلوقتي، استخدم «جهّز ملخص الطلب».","Payment opens soon. The buttons below are for testing only and take no money. To get the final price with shipping today, use the order summary.")}</p>
      <p class="pay-mode" id="payMode"></p>
      <div id="paypalButtons" class="paypal-slot"></div>
      <p class="tiny" id="payStatus"></p>
      <p class="tiny">{T("الدفع عبر PayPal. السعر النهائي مع الشحن بيتأكد قبل التحصيل، ولو القطعة مش متوفرة بنبلغك ونرجّع المبلغ كامل.","Pay by PayPal. The final price including shipping is confirmed before any charge; if a part is unavailable we tell you and refund in full.")}</p>
      <button class="btn btn-ghost btn-block" id="quoteBtn" type="button">{T("جهّز ملخص الطلب","Prepare order summary")}</button>
      <p class="tiny">{T("الملخص بيتجهز على جهازك كنسخة احتياطية لو الدفع مش متاح.","The summary is prepared on your device as a backup while payment is unavailable.")}</p>
    </div>
    <div class="quote-out" id="quoteOut" hidden>
      <h3>{T("ملخص الطلب","Order summary")}</h3>
      <textarea id="quoteText" rows="10" readonly></textarea>
      <button class="btn btn-sm" id="copyBtn" type="button">{T("انسخ","Copy")}</button>
      <span class="tiny" id="copyMsg"></span>
    </div>
  </aside>
</section>
'''
cartp += FOOT
open(OUT+"/cart.html","w",encoding="utf-8").write(cartp)

# ---------- about ----------
about = head("من نحن — مِحمل","About — Mihmal","متجر متخصص في البيللي والسيور بأرقام قطع أصلية.","A store specialised in bearings and belts with genuine part numbers.","about")
about += f'''
<section class="wrap prose">
  <h1>{T("من نحن","About")}</h1>
  <p>{T("مِحمل متجر متخصص في البيللي والسيور. بنبيع أرقام قطع أصلية من ماركات معروفة — SKF وNSK في البيللي، وGates وOptibelt في السيور — من مخازن موردين في أوروبا، ونشحن لكل العالم.","Mihmal is a store specialised in bearings and belts. We sell genuine part numbers from known brands — SKF and NSK for bearings, Gates and Optibelt for belts — sourced from European supplier warehouses and shipped worldwide.")}</p>
  <p>{T("بنشتغل بدون مخزون عندنا: بنأكد توفر القطعة عند المورد، بعدها بنشحن لعنوانك مباشرة. ده بيخلّي الأسعار أقل من متجر بيحمل مخزون كبير، والاختيار أوسع لأننا مش مربوطين بمخزن واحد.","We hold no stock: we confirm availability at the supplier, then ship to your address. That keeps prices lower than a store carrying large stock, and the range wider than a single warehouse allows.")}</p>
  <h2>{T("ليه بالرقم","Why part numbers")}</h2>
  <p>{T("قطعة الغيار بتتشرى بالرقم مش بالوصف. عشان كده أول حاجة في الصفحة الرئيسية هي البحث برقم القطعة، وتاني حاجة البحث بالمقاس — لو الرقم مش معاك، قيس القطر الداخلي والخارجي والعرض وابحث بيهم.","A part is bought by number, not by description. That is why the first thing on the home page is part-number search, and the second is size search — if you don't have the number, measure bore, outer diameter and width and search with those.")}</p>
  <h2>{T("الأمانة في البيانات","Straight answers")}</h2>
  <p>{T("المقاسات والماركات مكتوبة من صفحة المورد نفسها. لو قطعة مش متوفرة، بنقولك قبل الدفع. ولو القطعة مش مناسبة لاستخدامك، بنقولك بدل ما تكتشف بعد الشراء.","Dimensions and brands are taken from the supplier's own listing. If a part is unavailable, we tell you before payment. If it is wrong for your application, we say so rather than let you find out after buying.")}</p>
  <h2>{T("الزيوت والشحوم","Oils and greases")}</h2>
  <p>{T("قسم الزيوت والشحوم قيد التجهيز — هنفتحه لما نلاقي مورد بيشحن بسعر جملة، مش بأسعار تجزئة.","The oils and greases section is in preparation — we will open it once we have a supplier shipping at wholesale prices, not retail.")}</p>
</section>
'''
about += FOOT
open(OUT+"/about.html","w",encoding="utf-8").write(about)

# ---------- shipping ----------
ship = head("الشحن والجمرك — مِحمل","Shipping &amp; customs — Mihmal","الشحن من أوروبا، المدة، والجمرك.","Shipping from Europe, lead times, and customs.","shipping")
ship += f'''
<section class="wrap prose">
  <h1>{T("الشحن والجمرك","Shipping &amp; customs")}</h1>
  <p class="lead">{T("بنشحن من مخازن موردينا في أوروبا — إيطاليا وفرنسا وبولندا — إلى أي مكان في العالم.","We ship from our suppliers' warehouses in Europe — Italy, France and Poland — worldwide.")}</p>
  <h2>{T("المدة (تقديرية)","Lead times (estimated)")}</h2>
  <table class="specs">
    <tr><th>{T("أوروبا","Europe")}</th><td>{T("٣–٧ أيام عمل","3–7 business days")}</td></tr>
    <tr><th>{T("الخليج والشرق الأوسط","Gulf &amp; Middle East")}</th><td>{T("٥–٩ أيام عمل","5–9 business days")}</td></tr>
    <tr><th>{T("آسيا وأفريقيا","Asia &amp; Africa")}</th><td>{T("٧–١٢ يوم عمل","7–12 business days")}</td></tr>
    <tr><th>{T("الأمريكتان وأستراليا","Americas &amp; Australia")}</th><td>{T("٧–١٤ يوم عمل","7–14 business days")}</td></tr>
  </table>
  <p>{T("المدة بتبدأ من تأكيد المخزون، مش من لحظة الطلب. لو القطعة مش متوفرة بنبلغك بالبديل أو بمدة الانتظار قبل أي دفع.","Lead time starts from stock confirmation, not from the moment you order. If a part is unavailable we tell you the alternative or the wait before any payment.")}</p>
  <h2>{T("التتبع","Tracking")}</h2>
  <p>{T("كل شحنة بتتبعت برقم تتبع على الإيميل اللي كتبته.","Every shipment gets a tracking number sent to the email you provide.")}</p>
  <p class="notice">{T("الدفع في المتجر هيتفتح قريب. لحد ساعتها الطلبات بتتجهز كملخص، وبنأكد المخزون والسعر النهائي مع الشحن قبل أي تحصيل.","Checkout opens soon. Until then orders are prepared as a summary, and stock and the final price with shipping are confirmed before any charge.")}</p>
  <h2>{T("الجمرك والضرائب","Customs and taxes")}</h2>
  <p>{T("الأسعار لا تشمل الجمرك أو الضرائب المحلية في بلد التوصيل. الرسوم الجمركية على المستلم، وبتُحصّل من شركة الشحن قبل التسليم في أغلب البلدان.","Prices do not include customs duty or local taxes in the destination country. Duties are payable by the recipient and are usually collected by the courier before delivery.")}</p>
  <h2>{T("التغليف","Packaging")}</h2>
  <p>{T("القطع بتتشحن في علبتها الأصلية بحشو يحميها. القطع الثقيلة بتتشحن بشحن سريع، والخفيفة بالبريد.","Parts ship in their original box with protective packing. Heavy items go by express courier, light ones by post.")}</p>
</section>
'''
ship += FOOT
open(OUT+"/shipping.html","w",encoding="utf-8").write(ship)

# ---------- returns ----------
ret = head("الإرجاع — مِحمل","Returns — Mihmal","سياسة الإرجاع والاسترداد.","Return and refund policy.","returns")
ret += f'''
<section class="wrap prose">
  <h1>{T("الإرجاع","Returns")}</h1>
  <ul class="rules">
    <li>{T("١٤ يوم من الاستلام لإرجاع القطعة.","14 days from delivery to return a part.")}</li>
    <li>{T("القطعة ترجع بحالتها وفي علبتها الأصلية، من غير تركيب أو آثار استخدام.","The part must be unused, uninstalled and in its original box.")}</li>
    <li>{T("شحن الإرجاع على العميل، إلا لو القطعة وصلت غلط أو تالفة — ساعتها علينا.","Return shipping is paid by the customer, unless the part arrived wrong or damaged — then it is on us.")}</li>
    <li>{T("الاسترداد خلال ٥ أيام عمل بعد فحص القطعة، على نفس وسيلة الدفع.","Refund within 5 business days after inspection, to the original payment method.")}</li>
    <li>{T("عنوان الإرجاع في أوروبا بيتبعت مع تأكيد الطلب.","The European return address is sent with the order confirmation.")}</li>
  </ul>
  <h2>{T("القطع الغير قابلة للإرجاع","Non-returnable")}</h2>
  <p>{T("القطع المركبة أو المعدّلة أو اللي عليها آثار تشغيل، والقطع المخصوصة اللي بتتفصل بالطلب.","Installed or modified parts, parts showing signs of use, and custom-ordered items.")}</p>
</section>
'''
ret += FOOT
open(OUT+"/returns.html","w",encoding="utf-8").write(ret)

# ---------- contact ----------
con = head("تواصل — مِحمل","Contact — Mihmal","جهّز طلب عرض سعر أو استفسار عن قطعة.","Prepare a quote request or a part enquiry.","contact")
con += f'''
<section class="wrap prose">
  <h1>{T("تواصل","Contact")}</h1>
  <p>{T("قنوات التواصل المباشر هتتفتح مع تشغيل الدفع. لحد ساعتها، جهّز طلبك هنا: اكتب أرقام القطع والكميات وبلد التوصيل، وهيطلعلك ملخص جاهز تنسخه وتحتفظ بيه.","Direct contact channels open together with payments. Until then, prepare your request here: write the part numbers, quantities and destination country, and you'll get a ready summary to copy and keep.")}</p>
  <form id="quoteForm" class="order-form">
    <div class="two">
      <label>{T("الاسم","Name")}<input name="name"></label>
      <label>{T("الإيميل","Email")}<input name="email" type="email"></label>
    </div>
    <label>{T("البلد","Country")}<input name="country"></label>
    <label>{T("أرقام القطع والكميات","Part numbers and quantities")}<textarea name="parts" rows="4" placeholder="مثال: 6205-2RSH × 4، B60 × 2" data-ph-ar="مثال: 6205-2RSH × 4، B60 × 2" data-ph-en="e.g. 6205-2RSH × 4, B60 × 2"></textarea></label>
    <label>{T("تفاصيل إضافية","Anything else")}<textarea name="notes" rows="3"></textarea></label>
    <button class="btn" type="submit">{T("جهّز الطلب","Prepare request")}</button>
  </form>
  <div class="quote-out" id="contactOut" hidden>
    <h3>{T("طلبك جاهز","Your request is ready")}</h3>
    <textarea id="contactText" rows="9" readonly></textarea>
    <button class="btn btn-sm" id="contactCopy" type="button">{T("انسخ","Copy")}</button>
    <span class="tiny" id="contactMsg"></span>
  </div>
</section>
'''
con += FOOT
open(OUT+"/contact.html","w",encoding="utf-8").write(con)



# ---------- guides / articles ----------
arts = head("مقالات عن البيللي والسيور — مِحمل","Bearings and belts guides — Mihmal",
            "مقالات قصيرة عن اختيار البيللي والسيور وتركيبها وصيانتها.",
            "Short guides on choosing, fitting and maintaining bearings and belts.","articles")
cards = ""
for a in ARTICLES:
    cards += f'''<a class="art-card" href="article-{a["slug"]}.html">
  <h3>{T(a["title_ar"], a["title_en"])}</h3>
  <p>{T(a["desc_ar"], a["desc_en"])}</p>
  <span class="more">{T("اقرأ","Read")} <span class="i-ar">←</span><span class="i-en">→</span></span>
</a>'''
arts += f'''
<section class="wrap page-head">
  <h1>{T("مقالات","Guides")}</h1>
  <p class="muted">{T("١٥ مقال قصير عن البيللي والسيور: المقاسات، التركيب، الصيانة، والأعطال.","15 short guides on bearings and belts: sizes, fitting, maintenance and failures.")}</p>
</section>
<section class="wrap"><div class="art-grid">{cards}</div></section>
'''
arts += FOOT
open(OUT+"/articles.html","w",encoding="utf-8").write(arts)

for a in ARTICLES:
    body_ar = "".join(f'<div class="i-ar">{x}</div>' for x in a["body_ar"])
    body_en = "".join(f'<div class="i-en">{x}</div>' for x in a["body_en"])
    others = [x for x in ARTICLES if x["slug"] != a["slug"]][:3]
    more = "".join(f'<a href="article-{x["slug"]}.html">{T(x["title_ar"], x["title_en"])}</a>' for x in others)
    page = head(a["title_ar"], a["title_en"], a["desc_ar"], a["desc_en"], "article")
    page += f'''
<article class="wrap prose">
  <p class="crumbs"><a href="articles.html">{T("المقالات","Guides")}</a></p>
  <h1>{T(a["title_ar"], a["title_en"])}</h1>
  <div class="art-body">{body_ar}{body_en}</div>
  <div class="art-more">
    <h2>{T("مقالات تانية","More guides")}</h2>
    {more}
  </div>
</article>
'''
    page += FOOT
    open(OUT+f"/article-{a['slug']}.html","w",encoding="utf-8").write(page)


# ---------- confirmation ----------
confp = head("تأكيد الطلب — مِحمل","Order confirmation — Mihmal","تفاصيل طلبك ورقمه المرجعي.","Your order details and reference number.","confirm")
confp += f'''
<section class="wrap prose" id="confirmWrap">
  <h1>{T("تم استلام طلبك","Your order is in")}</h1>
  <p class="lead" id="confirmLine"></p>
  <div class="confirm-box" id="confirmBox"></div>
  <p class="muted">{T("مفيش فلوس بتتخصم قبل ما نأكد المخزون والسعر النهائي مع الشحن. لو القطعة مش متوفرة بنبلغك ونرجّع المبلغ كامل.","No money is charged before we confirm stock and the final price with shipping. If a part is unavailable we tell you and refund in full.")}</p>
  <p><a class="btn" href="catalog.html">{T("رجوع للكتالوج","Back to the catalogue")}</a></p>
</section>
'''
confp += FOOT
open(OUT+"/confirmation.html","w",encoding="utf-8").write(confp)

# ---------- 404 ----------
nf = head("الصفحة غير موجودة — مِحمل","Not found — Mihmal","الصفحة غير موجودة.","Page not found.","404")
nf += f'''<section class="wrap prose center"><h1>404</h1><p>{T("الصفحة غير موجودة.","This page does not exist.")}</p><p><a class="btn" href="index.html">{T("الرئيسية","Home")}</a></p></section>'''
nf += FOOT
open(OUT+"/404.html","w",encoding="utf-8").write(nf)

open(OUT+"/robots.txt","w",encoding="utf-8").write("User-agent: *\nAllow: /\n")
pages = ["index.html","catalog.html","product.html","cart.html","about.html","shipping.html","returns.html","contact.html","articles.html"]
sm = ['<?xml version="1.0" encoding="UTF-8"?>','<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p in pages:
    sm.append(f"  <url><loc>https://mihmal.pages.dev/{p}</loc></url>")
from urllib.parse import quote
for i in items:
    sm.append(f"  <url><loc>https://mihmal.pages.dev/product.html?sku={quote(i['sku'])}</loc></url>")
for a in ARTICLES:
    sm.append(f"  <url><loc>https://mihmal.pages.dev/article-{a['slug']}.html</loc></url>")
sm.append("</urlset>")
open(OUT+"/sitemap.xml","w",encoding="utf-8").write("\n".join(sm))

print("pages written:", len(os.listdir(OUT)))
