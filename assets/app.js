(function () {
  var P = window.MIHMAL_PRODUCTS || [];
  var RATES = window.MIHMAL_RATES || { USD: 1 };
  var LANG_KEY = "mihmal_lang", CUR_KEY = "mihmal_cur", CART_KEY = "mihmal_cart";
  var lang = localStorage.getItem(LANG_KEY) || (document.documentElement.lang === "en" ? "en" : "ar");
  var cur = localStorage.getItem(CUR_KEY) || "USD";

  /* ---------- language ---------- */
  function applyLang() {
    document.documentElement.lang = lang;
    document.documentElement.dir = lang === "ar" ? "rtl" : "ltr";
    var b = document.getElementById("langBtn");
    if (b) b.textContent = lang === "ar" ? "EN" : "عربي";
    document.querySelectorAll("option[data-ar]").forEach(function (o) {
      o.textContent = lang === "ar" ? o.getAttribute("data-ar") : o.getAttribute("data-en");
    });
    document.querySelectorAll("[data-ph-ar]").forEach(function (el) {
      var v = lang === "ar" ? el.getAttribute("data-ph-ar") : el.getAttribute("data-ph-en");
      if (v) el.setAttribute("placeholder", v);
    });
  }
  document.addEventListener("click", function (e) {
    if (e.target && e.target.id === "langBtn") {
      lang = lang === "ar" ? "en" : "ar";
      localStorage.setItem(LANG_KEY, lang);
      applyLang();
      renderPage();
    }
  });

  /* ---------- currency ---------- */
  var CUR_ORDER = ["USD","EUR","GBP","AED","SAR","QAR","KWD","BHD","OMR","JOD","TRY","MYR","IDR","AUD","CAD","SGD","INR"];
  function money(usd) {
    var r = RATES[cur] || 1;
    var v = usd * r;
    var digits = (cur === "IDR" || cur === "INR") ? 0 : 2;
    try {
      return new Intl.NumberFormat("en-US", {
        style: "currency", currency: cur, maximumFractionDigits: digits, minimumFractionDigits: digits
      }).format(v);
    } catch (err) {
      return (Math.round(v * 100) / 100) + " " + cur;
    }
  }
  function fmtUsd(usd) { return "$" + (Math.round(usd * 100) / 100).toFixed(2); }
  function buildCurSel() {
    var tools = document.querySelector(".head-tools");
    if (!tools || document.getElementById("curSel")) return;
    var s = document.createElement("select");
    s.id = "curSel"; s.className = "cur-sel"; s.setAttribute("aria-label", "Currency");
    CUR_ORDER.forEach(function (c) {
      var o = document.createElement("option"); o.value = c; o.textContent = c; s.appendChild(o);
    });
    s.value = cur;
    s.addEventListener("change", function () {
      cur = s.value; localStorage.setItem(CUR_KEY, cur); renderPrices();
    });
    tools.insertBefore(s, tools.firstChild);
  }
  function renderPrices() {
    document.querySelectorAll("[data-usd]").forEach(function (el) {
      el.textContent = money(parseFloat(el.getAttribute("data-usd")));
    });
    var st = document.getElementById("subTotal");
    if (st) renderCart();
  }

  /* ---------- cart ---------- */
  function getCart() { try { return JSON.parse(localStorage.getItem(CART_KEY)) || []; } catch (e) { return []; } }
  function setCart(c) { localStorage.setItem(CART_KEY, JSON.stringify(c)); paintCount(); }
  function paintCount() {
    var n = getCart().reduce(function (a, i) { return a + i.qty; }, 0);
    var el = document.getElementById("cartCount"); if (el) el.textContent = n;
  }
  function addToCart(sku, qty) {
    var c = getCart(), hit = c.filter(function (i) { return i.sku === sku; })[0];
    if (hit) hit.qty += (qty || 1); else c.push({ sku: sku, qty: qty || 1 });
    setCart(c);
  }
  function find(sku) { return P.filter(function (p) { return p.sku === sku; })[0]; }

  /* ---------- product artwork (brand-coloured, type-specific) ---------- */
  var BRAND_C = { "SKF": "#E30613", "NSK": "#0B4EA2", "Gates": "#1B3F94", "Optibelt": "#00843D" };
  function brandColor(b) { return BRAND_C[b] || "#c98a3c"; }
  function kindOf(p) {
    if (p.cat === "belt") {
      if (/8M/.test(p.sku)) return "htd";
      if (/^3VX/.test(p.sku)) return "cogged";
      return "v";
    }
    if (/30205|32205|30305/.test(p.sku)) return "tapered";
    if (/^22|^23|^21/.test(p.sku)) return "spherical";
    if (/^UC/.test(p.sku)) return "housed";
    return "ball";
  }
  function icon(p, size) {
    var s = size || 96, c = brandColor(p.brand), k = kindOf(p), g = "", i;
    var open = '<svg viewBox="0 0 100 100" width="' + s + '" height="' + s + '" aria-hidden="true">';
    var ring = '<circle cx="50" cy="50" r="39" fill="none" stroke="#2b2f36" stroke-width="11"/>' +
               '<circle cx="50" cy="50" r="45.5" fill="none" stroke="' + c + '" stroke-width="3"/>';
    if (k === "ball") {
      var n = /^63/.test(p.sku) ? 9 : (/^62/.test(p.sku) ? 8 : 7);
      var step = 360 / n;
      for (i = 0; i < 360; i += step) {
        g += '<circle cx="' + (50 + 26.5 * Math.cos(i * Math.PI / 180)).toFixed(1) + '" cy="' +
             (50 + 26.5 * Math.sin(i * Math.PI / 180)).toFixed(1) + '" r="5.4" fill="' + c + '"/>';
      }
      return open + ring + '<circle cx="50" cy="50" r="18.5" fill="none" stroke="#2b2f36" stroke-width="8"/>' + g + '</svg>';
    }
    if (k === "tapered") {
      for (i = 0; i < 360; i += 36) {
        g += '<rect x="46.6" y="13" width="6.8" height="12" rx="1.4" fill="' + c + '" transform="rotate(' + i + ' 50 50)"/>';
      }
      return open + ring + '<circle cx="50" cy="50" r="21" fill="none" stroke="#2b2f36" stroke-width="6"/>' + g + '</svg>';
    }
    if (k === "spherical") {
      for (i = 0; i < 360; i += 45) {
        g += '<ellipse cx="50" cy="19" rx="4.6" ry="7.6" fill="' + c + '" transform="rotate(' + i + ' 50 50)"/>';
      }
      return open + ring + '<circle cx="50" cy="50" r="20" fill="none" stroke="#2b2f36" stroke-width="6"/>' + g + '</svg>';
    }
    if (k === "housed") {
      return open +
        '<rect x="10" y="32" width="80" height="40" rx="7" fill="#2b2f36"/>' +
        '<circle cx="23" cy="52" r="4.6" fill="#f5f2ea"/><circle cx="77" cy="52" r="4.6" fill="#f5f2ea"/>' +
        '<circle cx="50" cy="52" r="16" fill="#f5f2ea"/>' +
        '<circle cx="50" cy="52" r="16" fill="none" stroke="' + c + '" stroke-width="4.5"/>' +
        '<circle cx="50" cy="52" r="6.5" fill="none" stroke="#2b2f36" stroke-width="3"/></svg>';
    }
    if (k === "htd") {
      g = '<circle cx="26" cy="50" r="13" fill="none" stroke="#2b2f36" stroke-width="6"/>' +
          '<circle cx="74" cy="50" r="13" fill="none" stroke="#2b2f36" stroke-width="6"/>' +
          '<path d="M26 22h48M26 78h48" stroke="' + c + '" stroke-width="7" stroke-linecap="round"/>';
      for (i = 0; i < 6; i++) {
        g += '<circle cx="' + (32 + i * 7.2).toFixed(1) + '" cy="22" r="2.1" fill="#f5f2ea"/>' +
             '<circle cx="' + (32 + i * 7.2).toFixed(1) + '" cy="78" r="2.1" fill="#f5f2ea"/>';
      }
      return open + g + '</svg>';
    }
    if (k === "cogged") {
      g = '<circle cx="26" cy="50" r="13" fill="none" stroke="#2b2f36" stroke-width="6"/>' +
          '<circle cx="74" cy="50" r="13" fill="none" stroke="#2b2f36" stroke-width="6"/>' +
          '<path d="M26 23h48M26 77h48" stroke="' + c + '" stroke-width="9" stroke-linecap="round"/>';
      for (i = 0; i < 9; i++) {
        g += '<path d="M' + (30 + i * 5).toFixed(1) + ' 17v12M' + (30 + i * 5).toFixed(1) + ' 71v12" stroke="' + c + '" stroke-width="2.4"/>';
      }
      return open + g + '</svg>';
    }
    return open +
      '<circle cx="26" cy="50" r="13" fill="none" stroke="#2b2f36" stroke-width="7"/>' +
      '<circle cx="74" cy="50" r="13" fill="none" stroke="#2b2f36" stroke-width="7"/>' +
      '<path d="M26 24h48M26 76h48" stroke="' + c + '" stroke-width="7" stroke-linecap="round"/></svg>';
  }
  function fillIcons() {
    document.querySelectorAll("[data-icon-cat]").forEach(function (el) {
      var size = parseInt(el.getAttribute("data-icon-size") || "96", 10);
      el.innerHTML = icon({
        cat: el.getAttribute("data-icon-cat"),
        brand: el.getAttribute("data-icon-brand") || "",
        sku: el.getAttribute("data-icon-sku") || ""
      }, size);
    });
  }
  function t(ar, en) { return lang === "ar" ? ar : en; }

  /* ---------- search matching ---------- */
  function norm(s) { return String(s || "").toUpperCase().replace(/\s+/g, "").replace(/[–—]/g, "-"); }
  function nums(s) {
    var m = String(s || "").match(/\d+(?:[.,]\d+)?/g);
    return m ? m.map(function (x) { return parseFloat(x.replace(",", ".")); }) : [];
  }
  function sizeQuery(q) {
    var parts = String(q).trim().split(/\s*[x×*]\s*|\s+/).filter(Boolean);
    if (parts.length < 2) return null;
    var n = parts.map(function (p) { return parseFloat(p.replace(",", ".")); });
    if (n.some(isNaN)) return null;
    return n;
  }
  function matches(p, q) {
    if (!q) return true;
    var nq = norm(q);
    if (norm(p.sku).indexOf(nq) > -1) return true;
    if (norm(p.brand).indexOf(nq) > -1) return true;
    if (norm(p.ar).indexOf(nq) > -1 || norm(p.en).indexOf(nq) > -1) return true;
    var sz = sizeQuery(q);
    if (sz) {
      var d = nums(p.dims);
      return sz.every(function (v) { return d.some(function (x) { return Math.abs(x - v) < 0.51; }); });
    }
    return false;
  }

  /* ---------- catalog ---------- */
  function renderCatalog() {
    var grid = document.getElementById("catalogGrid"); if (!grid) return;
    var qEl = document.getElementById("catQ"), cEl = document.getElementById("catCat"), bEl = document.getElementById("catBrand");
    var params = new URLSearchParams(location.search);
    if (params.get("q") && qEl) qEl.value = params.get("q");
    if (params.get("cat") && cEl) cEl.value = params.get("cat");
    function draw() {
      var q = qEl ? qEl.value : "", c = cEl ? cEl.value : "", b = bEl ? bEl.value : "";
      var list = P.filter(function (p) {
        return (!c || p.cat === c) && (!b || p.brand === b) && matches(p, q);
      });
      grid.innerHTML = list.map(function (p) {
        return '<article class="card"><a class="card-img" href="product.html?sku=' + encodeURIComponent(p.sku) + '">' +
          icon(p, 96) + '</a><div class="card-body"><div class="card-top"><span class="brandtag">' +
          (p.brand === "—" ? t("أصلي", "Genuine") : p.brand) + '</span><span class="dims" dir="ltr">' + p.dims +
          '</span></div><a class="card-name" dir="ltr" href="product.html?sku=' + encodeURIComponent(p.sku) + '">' + p.sku +
          '</a><p class="card-type">' + (lang === "ar" ? p.ar : p.en) + '</p><div class="card-buy">' +
          '<span class="price">' + money(p.price) + '</span>' +
          '<button class="btn btn-sm add" data-sku="' + p.sku + '">' + t("أضف للسلة", "Add") + '</button></div></div></article>';
      }).join("");
      var rc = document.getElementById("resCount");
      if (rc) rc.textContent = list.length + " " + t("قطعة", "items");
      var em = document.getElementById("emptyMsg"); if (em) em.hidden = list.length > 0;
    }
    [qEl, cEl, bEl].forEach(function (el) { if (el) el.addEventListener("input", draw); });
    draw();
  }

  /* ---------- product ---------- */
  function renderProduct() {
    var wrap = document.getElementById("productWrap"); if (!wrap) return;
    var sku = new URLSearchParams(location.search).get("sku") || "";
    var p = find(sku);
    if (!p) {
      wrap.innerHTML = '<div class="prose center"><h1>' + t("القطعة غير موجودة", "Part not found") +
        '</h1><p><a class="btn" href="catalog.html">' + t("الكتالوج", "Catalogue") + '</a></p></div>';
      return;
    }
    document.title = p.sku + " · Mihmal";
    document.getElementById("pImg").innerHTML = icon(p, 220);
    document.getElementById("pBrand").textContent = p.brand === "—" ? t("ماركة أصلية", "Genuine") : p.brand;
    document.getElementById("pSku").textContent = p.sku;
    document.getElementById("pType").textContent = lang === "ar" ? p.ar : p.en;
    document.getElementById("pPrice").textContent = money(p.price);
    document.getElementById("pAlt").textContent = cur === "USD" ? "" : fmtUsd(p.price) + " USD";
    document.getElementById("sBrand").textContent = p.brand === "—" ? t("ماركة أصلية", "Genuine") : p.brand;
    document.getElementById("sSku").textContent = p.sku;
    document.getElementById("sType").textContent = lang === "ar" ? p.ar : p.en;
    document.getElementById("sDims").textContent = p.dims;
    document.getElementById("sDims").setAttribute("dir", "ltr");
    document.getElementById("sSku").setAttribute("dir", "ltr");
    document.getElementById("pSku").setAttribute("dir", "ltr");
    document.getElementById("crumbSku").setAttribute("dir", "ltr");
    document.getElementById("crumbSku").textContent = p.sku;
    var add = document.getElementById("addBtn");
    add.onclick = function () {
      var q = parseInt(document.getElementById("qty").value, 10) || 1;
      addToCart(p.sku, q);
      add.textContent = t("تم — في السلة", "Added");
      setTimeout(function () { add.textContent = t("أضف للسلة", "Add to cart"); }, 1400);
    };
    var qi = document.getElementById("qty");
    document.querySelector(".qminus").onclick = function () { qi.value = Math.max(1, (parseInt(qi.value, 10) || 1) - 1); };
    document.querySelector(".qplus").onclick = function () { qi.value = Math.min(99, (parseInt(qi.value, 10) || 1) + 1); };
    var same = P.filter(function (x) { return x.sku !== p.sku && x.cat === p.cat && nums(x.dims).join(",") === nums(p.dims).join(","); });
    if (same.length) {
      var d = document.createElement("p");
      d.className = "note";
      d.innerHTML = t("قطع بنفس المقاس: ", "Same size: ") + same.map(function (x) {
        return '<a href="product.html?sku=' + encodeURIComponent(x.sku) + '">' + x.sku + "</a>";
      }).join(" · ");
      document.querySelector(".product-info").appendChild(d);
    }
  }

  /* ---------- cart page ---------- */
  function renderCart() {
    var box = document.getElementById("cartItems"); if (!box) return;
    var c = getCart();
    box.innerHTML = c.map(function (line) {
      var p = find(line.sku); if (!p) return "";
      return '<div class="cart-row"><div class="thumb">' + icon(p, 44) + '</div>' +
        '<div><h4><a href="product.html?sku=' + encodeURIComponent(p.sku) + '">' + p.sku + '</a></h4>' +
        '<div class="sub">' + (lang === "ar" ? p.ar : p.en) + ' · <span dir="ltr">' + p.dims + '</span></div>' +
        '<div class="sub qtyline"><span class="qbox"><a href="#" data-minus="' + p.sku + '">−</a><b>' + line.qty +
        '</b><a href="#" data-plus="' + p.sku + '">+</a></span><button class="rm" data-rm="' + p.sku + '">' + t("حذف", "Remove") + '</button></div></div>' +
        '<span class="price">' + money(p.price * line.qty) + '</span><span></span></div>';
    }).join("");
    var empty = document.getElementById("cartEmpty"); if (empty) empty.hidden = c.length > 0;
    var sub = c.reduce(function (a, l) { var p = find(l.sku); return a + (p ? p.price * l.qty : 0); }, 0);
    var st = document.getElementById("subTotal"), gt = document.getElementById("grandTotal");
    if (st) st.textContent = money(sub);
    if (gt) gt.textContent = money(sub);
  }
  document.addEventListener("click", function (e) {
    var el = e.target;
    if (el.classList && el.classList.contains("add")) {
      addToCart(el.getAttribute("data-sku"), 1);
      var old = el.textContent;
      el.textContent = t("تم", "Added");
      setTimeout(function () { el.textContent = old; }, 1200);
    }
    if (el.getAttribute && el.getAttribute("data-rm")) {
      e.preventDefault();
      setCart(getCart().filter(function (i) { return i.sku !== el.getAttribute("data-rm"); }));
      renderCart();
    }
    if (el.getAttribute && (el.getAttribute("data-plus") || el.getAttribute("data-minus"))) {
      e.preventDefault();
      var sku = el.getAttribute("data-plus") || el.getAttribute("data-minus");
      var d = el.getAttribute("data-plus") ? 1 : -1;
      var c = getCart().map(function (i) {
        if (i.sku === sku) i.qty = Math.max(0, i.qty + d);
        return i;
      }).filter(function (i) { return i.qty > 0; });
      setCart(c); renderCart();
    }
  });

  function orderSummary() {
    var c = getCart();
    var f = document.getElementById("orderForm");
    var get = function (n) { return f && f.elements[n] ? f.elements[n].value : ""; };
    var lines = [];
    lines.push(t("طلب من مِحمل", "Mihmal order request"));
    lines.push(t("الاسم: ", "Name: ") + get("name"));
    lines.push(t("الإيميل: ", "Email: ") + get("email"));
    lines.push(t("البلد: ", "Country: ") + get("country") + " — " + t("المدينة: ", "City: ") + get("city"));
    lines.push(t("العنوان: ", "Address: ") + get("address") + (get("zip") ? " — " + get("zip") : ""));
    if (get("phone")) lines.push(t("الهاتف: ", "Phone: ") + get("phone"));
    lines.push("");
    lines.push(t("القطع:", "Items:"));
    var total = 0;
    c.forEach(function (l) {
      var p = find(l.sku); if (!p) return;
      total += p.price * l.qty;
      lines.push("  " + p.sku + " × " + l.qty + "  (" + p.dims + ")  = $" + (p.price * l.qty).toFixed(2));
    });
    lines.push("");
    lines.push(t("الإجمالي الفرعي: ", "Subtotal: ") + "$" + total.toFixed(2) + " USD");
    lines.push(t("الشحن والجمرك: ", "Shipping & customs: ") + t("يُحسب بعد تأكيد المخزون", "calculated after stock confirmation"));
    if (get("notes")) { lines.push(""); lines.push(t("ملاحظات: ", "Notes: ") + get("notes")); }
    lines.push("");
    lines.push(t("رقم مرجعي: ", "Reference: ") + "MHM-" + Date.now().toString().slice(-6));
    return lines.join("\n");
  }
  var quoteBtn = document.getElementById("quoteBtn");
  if (quoteBtn) quoteBtn.addEventListener("click", function () {
    var out = document.getElementById("quoteOut"), ta = document.getElementById("quoteText");
    ta.value = orderSummary(); out.hidden = false; ta.focus(); ta.select();
  });
  var copyBtn = document.getElementById("copyBtn");
  if (copyBtn) copyBtn.addEventListener("click", function () {
    var ta = document.getElementById("quoteText"); ta.select();
    try { document.execCommand("copy"); } catch (e) {}
    document.getElementById("copyMsg").textContent = t("اتنسخ", "Copied");
  });

  /* ---------- contact form ---------- */
  var cf = document.getElementById("quoteForm");
  if (cf) cf.addEventListener("submit", function (e) {
    e.preventDefault();
    var g = function (n) { return cf.elements[n].value; };
    var txt = [
      t("استفسار من مِحمل", "Mihmal enquiry"),
      t("الاسم: ", "Name: ") + g("name"),
      t("الإيميل: ", "Email: ") + g("email"),
      t("البلد: ", "Country: ") + g("country"),
      "",
      t("القطع: ", "Parts: ") + g("parts"),
      g("notes") ? t("ملاحظات: ", "Notes: ") + g("notes") : "",
      "",
      t("مرجع: ", "Ref: ") + "MHM-C" + Date.now().toString().slice(-5)
    ].join("\n");
    var out = document.getElementById("contactOut"), ta = document.getElementById("contactText");
    ta.value = txt; out.hidden = false; ta.focus(); ta.select();
  });
  var cc = document.getElementById("contactCopy");
  if (cc) cc.addEventListener("click", function () {
    var ta = document.getElementById("contactText"); ta.select();
    try { document.execCommand("copy"); } catch (e) {}
    document.getElementById("contactMsg").textContent = t("اتنسخ", "Copied");
  });

  /* ---------- PayPal Smart Buttons ---------- */
  function cfg() { return window.MIHMAL_CONFIG || {}; }
  function payStatus(msg) { var el = document.getElementById("payStatus"); if (el) el.textContent = msg || ""; }
  function formReady() {
    var f = document.getElementById("orderForm"); if (!f) return false;
    var need = ["name", "email", "country", "city", "address"], ok = true;
    need.forEach(function (n) {
      var el = f.elements[n]; if (!el) return;
      if (!String(el.value || "").trim()) { el.classList.add("bad"); ok = false; }
      else el.classList.remove("bad");
    });
    if (!ok) payStatus(t("كمّل بيانات التوصيل الأول.", "Fill in the delivery details first."));
    return ok;
  }
  function cartTotal() {
    return getCart().reduce(function (a, l) { var p = find(l.sku); return a + (p ? p.price * l.qty : 0); }, 0);
  }
  function orderPayload() {
    var c = getCart().filter(function (l) { return find(l.sku); });
    if (!c.length) return null;
    var cur = cfg().paypalCurrency || "USD";
    var total = 0, items = c.map(function (l) {
      var p = find(l.sku);
      total += p.price * l.qty;
      return {
        name: p.sku, sku: p.sku, quantity: String(l.qty),
        unit_amount: { currency_code: cur, value: p.price.toFixed(2) },
        category: "PHYSICAL_GOODS"
      };
    });
    total = Math.round(total * 100) / 100;
    return {
      description: "Mihmal order",
      amount: {
        currency_code: cur, value: total.toFixed(2),
        breakdown: { item_total: { currency_code: cur, value: total.toFixed(2) } }
      },
      items: items
    };
  }
  function makeRef() {
    var d = new Date();
    var p = function (n) { return (n < 10 ? "0" : "") + n; };
    var r = Math.floor(1000 + Math.random() * 9000);
    return "MHM-" + String(d.getFullYear()).slice(2) + p(d.getMonth() + 1) + p(d.getDate()) + "-" + r;
  }
  function delivery() {
    var f = document.getElementById("orderForm");
    if (!f) return {};
    var g = function (n) { return f.elements[n] ? String(f.elements[n].value || "").trim() : ""; };
    return { name: g("name"), email: g("email"), country: g("country"), city: g("city"),
             address: g("address"), zip: g("zip"), phone: g("phone"), notes: g("notes") };
  }
  function sendOrder(rec) {
    var c = cfg();
    if (c.web3formsAccessKey) {
      try {
        fetch("https://api.web3forms.com/submit", {
          method: "POST",
          headers: { "Content-Type": "application/json", Accept: "application/json" },
          body: JSON.stringify({
            access_key: c.web3formsAccessKey,
            subject: "Mihmal order " + rec.ref,
            from_name: "Mihmal store",
            replyto: rec.delivery.email || rec.payerEmail || "",
            reference: rec.ref,
            total: rec.currency + " " + rec.total,
            paypal_transaction: rec.paypalOrderId,
            payer_email: rec.payerEmail,
            customer: [rec.delivery.name, rec.delivery.email, rec.delivery.phone].filter(Boolean).join(" | "),
            ship_to: [rec.delivery.address, rec.delivery.city, rec.delivery.zip, rec.delivery.country].filter(Boolean).join(", "),
            items: rec.items.map(function (i) { return i.sku + " x" + i.qty + " (" + i.name + ")"; }).join("; "),
            notes: rec.delivery.notes || ""
          })
        });
      } catch (e) {}
    }
    if (c.orderWebhookUrl) {
      try {
        fetch(c.orderWebhookUrl, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(rec) });
      } catch (e) {}
    }
  }
  function recordOrder(details, ref) {
    var rec = {
      ref: ref,
      date: new Date().toISOString(),
      currency: (details.purchase_units && details.purchase_units[0] && details.purchase_units[0].amount.currency_code) || cfg().paypalCurrency || "USD",
      total: (details.purchase_units && details.purchase_units[0] && details.purchase_units[0].amount.value) || cartTotal().toFixed(2),
      paypalOrderId: details.id || "",
      paypalStatus: details.status || "",
      payerEmail: (details.payer && details.payer.email_address) || "",
      payerName: (details.payer && details.payer.name && (details.payer.name.given_name || "")) || "",
      delivery: delivery(),
      items: getCart().map(function (l) {
        var p = find(l.sku);
        return { sku: l.sku, qty: l.qty, price: p ? p.price : 0, name: p ? (lang === "ar" ? p.ar : p.en) : "" };
      })
    };
    try {
      localStorage.setItem("mihmal_last_order", JSON.stringify(rec));
      var all = JSON.parse(localStorage.getItem("mihmal_orders") || "[]");
      all.push(rec); localStorage.setItem("mihmal_orders", JSON.stringify(all));
    } catch (e) {}
    sendOrder(rec);
    setCart([]);
    return rec;
  }
  function loadPayPal(cb) {
    if (window.paypal) return cb();
    var c = cfg();
    var s = document.createElement("script");
    s.src = "https://www.paypal.com/sdk/js?client-id=" + encodeURIComponent(c.paypalClientId) +
      "&currency=" + encodeURIComponent(c.paypalCurrency || "USD") +
      "&intent=capture&components=buttons";
    s.onload = cb;
    s.onerror = function () { payStatus(t("تعذر تحميل PayPal. استخدم «جهّز ملخص الطلب».", "Could not load PayPal. Use the order summary instead.")); };
    document.head.appendChild(s);
  }
  function renderPayPal() {
    var slot = document.getElementById("paypalButtons"); if (!slot) return;
    var c = cfg(), mode = document.getElementById("payMode");
    if (mode) mode.textContent = c.mode === "sandbox"
      ? t("وضع تجريبي: الأزرار شغالة للتجربة ومفيش فلوس بتتحرك.", "Sandbox mode: buttons work for testing and no real money moves.")
      : t("الدفع الآمن عبر PayPal.", "Secure payment with PayPal.");
    if (!c.paypalClientId) {
      slot.innerHTML = '<p class="muted">' + t("الدفع هيتفتح قريباً.", "Payments open soon.") + "</p>";
      return;
    }
    loadPayPal(function () {
      if (!window.paypal) return;
      if (!getCart().length) {
        slot.innerHTML = '<p class="muted">' + t("السلة فاضية.", "Your cart is empty.") + "</p>";
        return;
      }
      window.paypal.Buttons({
        style: { shape: "rect", color: "gold", layout: "vertical", label: "paypal", height: 44 },
        onClick: function (data, actions) {
          if (!getCart().length) { payStatus(t("السلة فاضية.", "Your cart is empty.")); return actions.reject(); }
          if (!formReady()) return actions.reject();
          payStatus("");
          return actions.resolve();
        },
        createOrder: function (data, actions) {
          var payload = orderPayload();
          if (!payload) return actions.reject();
          return actions.order.create({ purchase_units: [payload] });
        },
        onApprove: function (data, actions) {
          payStatus(t("بنأكد الدفع…", "Confirming payment…"));
          return actions.order.capture().then(function (details) {
            var rec = recordOrder(details, makeRef());
            window.location.href = "confirmation.html?ref=" + encodeURIComponent(rec.ref);
          }).catch(function () {
            payStatus(t("تم الدفع بس التسجيل وقع. ابعتلنا رقم العملية من PayPal.", "Payment went through but the record failed. Send us the PayPal transaction id."));
          });
        },
        onCancel: function () { payStatus(t("الدفع اتلغى. السلة زي ما هي.", "Payment cancelled. Your cart is unchanged.")); },
        onError: function () { payStatus(t("حصل خطأ في الدفع. جرّب تاني أو استخدم «جهّز ملخص الطلب».", "Payment error. Try again or use the order summary.")); }
      }).render("#paypalButtons");
    });
  }
  function renderConfirm() {
    var box = document.getElementById("confirmBox"); if (!box) return;
    var ref = new URLSearchParams(location.search).get("ref") || "";
    var rec = null;
    try { rec = JSON.parse(localStorage.getItem("mihmal_last_order") || "null"); } catch (e) {}
    var line = document.getElementById("confirmLine");
    if (!rec) {
      if (line) line.textContent = t("مفيش طلب محفوظ على هذا الجهاز.", "No order is saved on this device.");
      box.innerHTML = '<p class="muted">' + t("لو دفعت من جهاز تاني، ابعتلنا رقم العملية من PayPal.", "If you paid on another device, send us the PayPal transaction id.") + "</p>";
      return;
    }
    if (line) line.textContent = t("رقم الطلب: ", "Order reference: ") + (ref || rec.ref);
    var rows = (rec.items || []).map(function (it) {
      return '<tr><td dir="ltr">' + it.sku + '</td><td>' + it.qty + '</td><td>' + money(it.price * it.qty) + "</td></tr>";
    }).join("");
    box.innerHTML =
      '<table class="specs"><tr><th>' + t("المرجع", "Reference") + '</th><td dir="ltr">' + rec.ref + "</td></tr>" +
      '<tr><th>' + t("التاريخ", "Date") + "</th><td><span dir=\"ltr\">" + new Date(rec.date).toLocaleString("en-GB") + "</span></td></tr>" +
      '<tr><th>' + t("الإجمالي المدفوع", "Total paid") + "</th><td>" + rec.currency + " " + rec.total + "</td></tr>" +
      '<tr><th>' + t("عملية PayPal", "PayPal transaction") + '</th><td dir="ltr">' + (rec.paypalOrderId || "-") + "</td></tr>" +
      (rec.payerEmail ? '<tr><th>' + t("إيميل الدفع", "Payment email") + '</th><td dir="ltr">' + rec.payerEmail + "</td></tr>" : "") +
      "</table>" +
      '<table class="specs"><tr><th>' + t("القطعة", "Part") + "</th><th>" + t("الكمية", "Qty") + "</th><th>" + t("الإجمالي", "Total") + "</th></tr>" + rows + "</table>";
  }

  function renderPage() {
    buildCurSel();
    fillIcons();
    renderPrices();
    var page = document.body.getAttribute("data-page");
    if (page === "catalog") renderCatalog();
    if (page === "product") renderProduct();
    if (page === "cart") { renderCart(); renderPayPal(); }
    if (page === "confirm") renderConfirm();
    paintCount();
  }

  applyLang();
  document.addEventListener("DOMContentLoaded", renderPage);
  if (document.readyState !== "loading") renderPage();
})();
