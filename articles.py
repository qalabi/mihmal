# -*- coding: utf-8 -*-
# Short guides. Each: slug, title, description, body (list of HTML blocks).
ARTICLES = [
{
 "slug": "read-bearing-number",
 "title_ar": "إزاي تقرأ رقم البيللي: 6205-2RSH كمثال",
 "title_en": "How to read a bearing number: 6205-2RSH",
 "desc_ar": "شرح بسيط لأجزاء رقم البيللي: السلسلة، المقاس، نوع السيل، والخلوص.",
 "desc_en": "A plain breakdown of a bearing designation: series, bore, seal type and clearance.",
 "body_ar": [
  "<p>رقم البيللي مش رقم عشوائي — كل جزء منه بيقول حاجة. خد 6205-2RSH كمثال:</p>",
  "<ul><li><b>6</b> = نوع البيللي: كرة أخدود عميق (deep groove ball bearing).</li>"
  "<li><b>2</b> = السلسلة: 2 سلسلة خفيفة، 3 سلسلة أثقل شوية، 0 أخف.</li>"
  "<li><b>05</b> = القطر الداخلي. آخر رقمين × 5 = القطر بالمليمتر. يعني 05 = 25 مم. (استثناءات: 00 = 10 مم، 01 = 12 مم، 02 = 15 مم، 03 = 17 مم.)</li>"
  "<li><b>2RS</b> = سيل مطاطي على الوشين.</li><li><b>H</b> = تصميم داخلي من الشركة المصنعة (مش بيغيّر المقاسات).</li></ul>",
  "<p>يعني 6205-2RSH = بيللي كرة أخدود عميق، قطر داخلي 25 مم، بسيل مطاطي على الوشين. القطر الخارجي والعرض مش مكتوبين في الرقم، لكنهم ثابتين لكل مقاس في السلسلة: 6205 دايمًا 25 × 52 × 15.</p>",
  "<h3>حروف بتشوفها كتير</h3>",
  "<ul><li><b>ZZ أو 2Z</b>: غطاء معدني على الوشين.</li><li><b>RS أو 2RS</b>: سيل مطاطي على الوشين.</li><li><b>C3</b>: خلوص داخلي أكبر من الطبيعي (للتشغيل الحراري).</li><li><b>N أو NR</b>: فيه مجرى وحلقة تثبيت على القطر الخارجي.</li><li><b>M</b>: نحاس أو معدن في القفص.</li></ul>",
  "<p>لو لقيت رقم غريب على بيللي قديم، صوّره وابعتلنا — بنقدر نطابقه من المقاسات.</p>"
 ],
 "body_en": [
  "<p>A bearing designation is not random: every part of it means something. Take 6205-2RSH:</p>",
  "<ul><li><b>6</b> = bearing type: single row deep groove ball bearing.</li>"
  "<li><b>2</b> = series: 2 is light, 3 is heavier, 0 is extra light.</li>"
  "<li><b>05</b> = bore. The last two digits times five give the bore in millimetres, so 05 = 25 mm. (Exceptions: 00 = 10 mm, 01 = 12 mm, 02 = 15 mm, 03 = 17 mm.)</li>"
  "<li><b>2RS</b> = rubber seal on both sides.</li><li><b>H</b> = an internal design suffix; it does not change the dimensions.</li></ul>",
  "<p>So 6205-2RSH is a deep groove ball bearing with a 25 mm bore, sealed both sides. Outside diameter and width are not in the number, but they are fixed for each series size: 6205 is always 25 × 52 × 15.</p>",
  "<h3>Suffixes you will meet</h3>",
  "<ul><li><b>ZZ or 2Z</b>: metal shield both sides.</li><li><b>RS or 2RS</b>: rubber seal both sides.</li><li><b>C3</b>: larger than normal internal clearance, for heat.</li><li><b>N or NR</b>: snap ring groove on the outside diameter.</li><li><b>M</b>: machined metal or brass cage.</li></ul>",
  "<p>If the marking on an old part is gone, send us a photo: dimensions are usually enough to identify it.</p>"
 ]
},
{
 "slug": "measure-a-bearing",
 "title_ar": "إزاي تقيس بيللي لو الرقم ممسوح",
 "title_en": "How to measure a bearing when the number is gone",
 "desc_ar": "ثلاث قياسات تكفي لتحديد البيللي: القطر الداخلي، الخارجي، والعرض.",
 "desc_en": "Three measurements identify almost any bearing: bore, outside diameter and width.",
 "body_ar": [
  "<p>الرقم بيمسح من الشحم والصدأ بسرعة. الحل مش البحث بالشكل، الحل ثلاثة قياسات بكاليبر (فرجار):</p>",
  "<ol><li><b>القطر الداخلي</b>: فتحة البيللي من جوه.</li><li><b>القطر الخارجي</b>: أكبر عرض للبيللي.</li><li><b>العرض</b>: سمك البيللي.</li></ol>",
  "<p>الثلاثة بالمليمتر، وبعدين ابحث بيهم على المتجر: اكتب <span dir=\"ltr\">25×52×15</span> بدل أي رقم قطعة. البحث بالمقاس بيرجّع كل القطع اللي بنفس الأبعاد، وتقدر تختار الماركة اللي تناسبك.</p>",
  "<h3>نصايح دقة</h3>",
  "<ul><li>قيس على ٣ اتجاهات وخد المتوسط — البيللي المستعمل بيكون مش دائري تمامًا.</li><li>ماتقيسش البيللي وهو مركّب على العمود.</li><li>لو الرقم باين جزئيًا، ابحث بالجزء اللي فاضل: <span dir=\"ltr\">6205</span> كفاية.</li></ul>",
  "<p>ملاحظة مهمة: نفس المقاس ممكن يبقى بسيل أو بغطاء معدني، والاتنين بيشتغلوا في نفس المكان في أغلب الحالات. لو المكان فيه تراب ومياه، اختار السيل المطاطي.</p>"
 ],
 "body_en": [
  "<p>Markings disappear under grease and rust. The answer is not visual matching, it is three caliper measurements:</p>",
  "<ol><li><b>Bore</b>: the inside diameter.</li><li><b>Outside diameter</b>: the widest point.</li><li><b>Width</b>: the thickness.</li></ol>",
  "<p>Then search by those numbers: type <span dir=\"ltr\">25×52×15</span> instead of a part number. Size search returns every part with those dimensions so you can choose the brand.</p>",
  "<h3>Measuring tips</h3>",
  "<ul><li>Measure in three directions and take the average; a used bearing is rarely perfectly round.</li><li>Never measure a bearing that is still mounted on a shaft.</li><li>If part of the number survives, search that: <span dir=\"ltr\">6205</span> is enough.</li></ul>",
  "<p>Same size does not mean same sealing: sealed and shielded versions usually interchange, but in dust or water always choose the rubber seal.</p>"
 ]
},
{
 "slug": "bearing-size-chart",
 "title_ar": "جدول مقاسات البيللي الشائعة",
 "title_en": "Common bearing sizes chart",
 "desc_ar": "مقاسات سلاسل 6000 و6200 و6300 بالمليمتر، وطرق البحث بيهم.",
 "desc_en": "Bore, outside diameter and width for the 6000, 6200 and 6300 series.",
 "body_ar": [
  "<p>أكتر المقاسات اللي بتتطلب في الورش والمصانع، بالمليمتر (داخلي × خارجي × عرض):</p>",
  "<table class=\"specs\"><tr><th>الرقم</th><th>المقاس</th></tr>"
  "<tr><td><span dir=\"ltr\">608</span></td><td><span dir=\"ltr\">8 × 22 × 7</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6000</span></td><td><span dir=\"ltr\">10 × 26 × 8</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6004</span></td><td><span dir=\"ltr\">20 × 42 × 12</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6200</span></td><td><span dir=\"ltr\">10 × 30 × 9</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6201</span></td><td><span dir=\"ltr\">12 × 32 × 10</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6203</span></td><td><span dir=\"ltr\">17 × 40 × 12</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6204</span></td><td><span dir=\"ltr\">20 × 47 × 14</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6205</span></td><td><span dir=\"ltr\">25 × 52 × 15</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6206</span></td><td><span dir=\"ltr\">30 × 62 × 16</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6305</span></td><td><span dir=\"ltr\">25 × 62 × 17</span></td></tr></table>",
  "<p>السلسلة 6 أخف، 62 أوسع انتشارًا، 63 بيشيل حمل أكبر بنفس القطر الداخلي. لو مكانك بيشيل حمل تقيل ومحتاج نفس القطر الداخلي، غالبًا 63 هو الاختيار — بشرط إن القطر الخارجي يسمح.</p>",
  "<p>للبحث: اكتب المقاس في خانة البحث، أو ابحث بالرقم لو معاك.</p>"
 ],
 "body_en": [
  "<p>The sizes most often requested in workshops and plants, in millimetres (bore × outside diameter × width):</p>",
  "<table class=\"specs\"><tr><th>Part</th><th>Size</th></tr>"
  "<tr><td><span dir=\"ltr\">608</span></td><td><span dir=\"ltr\">8 × 22 × 7</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6000</span></td><td><span dir=\"ltr\">10 × 26 × 8</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6004</span></td><td><span dir=\"ltr\">20 × 42 × 12</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6200</span></td><td><span dir=\"ltr\">10 × 30 × 9</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6201</span></td><td><span dir=\"ltr\">12 × 32 × 10</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6203</span></td><td><span dir=\"ltr\">17 × 40 × 12</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6204</span></td><td><span dir=\"ltr\">20 × 47 × 14</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6205</span></td><td><span dir=\"ltr\">25 × 52 × 15</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6206</span></td><td><span dir=\"ltr\">30 × 62 × 16</span></td></tr>"
  "<tr><td><span dir=\"ltr\">6305</span></td><td><span dir=\"ltr\">25 × 62 × 17</span></td></tr></table>",
  "<p>Series 6 is the lightest, 62 the most common, 63 carries more load for the same bore. If your application is heavy and the bore is fixed, 63 is usually the answer, provided the outside diameter fits.</p>",
  "<p>To search: type the size in the search box, or the part number if you have it.</p>"
 ]
},
{
 "slug": "worn-bearing-signs",
 "title_ar": "إزاي تعرف إن البيللي تعبان قبل ما يسيب",
 "title_en": "How to tell a bearing is failing before it lets go",
 "desc_ar": "أصوات، حرارة، اهتزاز، وشحم أسود: أربع علامات بتسبق التوقف.",
 "desc_en": "Noise, heat, vibration and black grease: four signs that come before a breakdown.",
 "body_ar": [
  "<p>البيللي نادرًا بيسيب من غير إنذار. أربع علامات بتظهر قبله بأيام أو أسابيع:</p>",
  "<ol><li><b>صوت</b>: طنين مستمر بيزيد مع السرعة، أو طقطقة منتظمة. الطقطقة عادةً خبطة في مسار الكرة أو جسم غريب.</li>"
  "<li><b>حرارة</b>: البيللي السليم بيسخن شوية ويثبت. لو الحرارة بتزيد مع الوقت، التشحيم خلص أو الخلوص ضاع.</li>"
  "<li><b>اهتزاز</b>: حِس البيللي بإيدك على الهيكل؛ الاهتزاز المتزايد معناه تلف في المسار.</li>"
  "<li><b>شحم أسود أو متسرب</b>: شحم بقى أسود وله ريح محروق = حرارة زايدة. تسريب من السيل = الغبار دخل.</li></ol>",
  "<h3>إيه اللي بيكسر البيللي بسرعة</h3>",
  "<ul><li>الطرق عليه أثناء التركيب (بيخبط مسار الكرة).</li><li>سير مشدود زيادة، بيحمّل على البيللي حمل جانبي مش معمول له.</li><li>تركيب بميل بسيط على العمود.</li><li>شحم زيادة أو نقصان.</li><li>غبار ومياه من غير سيل مناسب.</li></ul>",
  "<p>لو البيللي بقى بيسخن أو بيصرخ، متستناش. سعر القطعة أرخص بكتير من تلف العمود أو الوقفة.</p>"
 ],
 "body_en": [
  "<p>A bearing rarely fails without warning. Four signs show up days or weeks before:</p>",
  "<ol><li><b>Noise</b>: a steady hum that rises with speed, or a regular clicking. Clicking usually means a dent in the raceway or a particle inside.</li>"
  "<li><b>Heat</b>: a healthy bearing warms up and settles. Heat that keeps climbing means lubrication is gone or clearance is lost.</li>"
  "<li><b>Vibration</b>: feel the housing; growing vibration means raceway damage.</li>"
  "<li><b>Black or leaking grease</b>: black, burnt-smelling grease means overheating. A leaking seal means dust is getting in.</li></ol>",
  "<h3>What kills a bearing early</h3>",
  "<ul><li>Hammering it during installation, which dents the raceway.</li><li>An over-tensioned belt loading the bearing sideways.</li><li>Fitting it slightly off-square on the shaft.</li><li>Too much or too little grease.</li><li>Dust and water without a proper seal.</li></ul>",
  "<p>Once it runs hot or squeals, do not wait. A bearing costs far less than a damaged shaft or a stopped line.</p>"
 ]
},
{
 "slug": "2rs-or-zz",
 "title_ar": "2RS ولا ZZ: إزاي تختار السيل",
 "title_en": "2RS or ZZ: choosing the seal",
 "desc_ar": "الفرق بين السيل المطاطي والغطاء المعدني ومتى تختار كل واحد.",
 "desc_en": "Rubber seal versus metal shield, and when each one is right.",
 "body_ar": [
  "<p>نفس المقاس بيتوفر بنوعين من الإغلاق، والاختيار بينهم بيحدد عمر البيللي:</p>",
  "<table class=\"specs\"><tr><th>النوع</th><th>الميزة</th><th>العيب</th></tr>"
  "<tr><td><span dir=\"ltr\">2RS</span></td><td>منع قوي للغبار والمياه</td><td>احتكاك أعلى، سرعة قصوى أقل</td></tr>"
  "<tr><td><span dir=\"ltr\">ZZ</span></td><td>احتكاك أقل وسرعة أعلى</td><td>حماية ضعيفة من المياه والغبار الناعم</td></tr></table>",
  "<p>القاعدة العملية: في جو فيه تراب أو رطوبة أو غسيل — <b>2RS</b>. في تشغيل نظيف وسرعات عالية — <b>ZZ</b>. لو مش متأكد، السيل المطاطي غالبًا أأمن.</p>",
  "<p>الاتنين بيتشحموا من المصنع ومش محتاجين تشحيم إضافي في أغلب الاستخدامات. ماتشيلش السيل عشان «تشحم» — ده بيدخّل التراب.</p>"
 ],
 "body_en": [
  "<p>The same size usually comes with two sealing options, and the choice decides how long it lasts:</p>",
  "<table class=\"specs\"><tr><th>Type</th><th>Strength</th><th>Weakness</th></tr>"
  "<tr><td><span dir=\"ltr\">2RS</span></td><td>Strong against dust and water</td><td>More friction, lower top speed</td></tr>"
  "<tr><td><span dir=\"ltr\">ZZ</span></td><td>Low friction, higher speed</td><td>Weak against water and fine dust</td></tr></table>",
  "<p>Practical rule: dusty, damp or washdown environment — <b>2RS</b>. Clean running and high speed — <b>ZZ</b>. If you are unsure, the rubber seal is the safer choice.</p>",
  "<p>Both arrive pre-greased and need no extra lubrication in most applications. Do not remove the seal to “add grease”: that is how the dirt gets in.</p>"
 ]
},
{
 "slug": "c3-clearance",
 "title_ar": "C3 ولا خلوص عادي؟",
 "title_en": "C3 or normal clearance?",
 "desc_ar": "إمتى تحتاج خلوص داخلي أكبر، وإيه اللي يحصل لو اخترت غلط.",
 "desc_en": "When to ask for extra internal clearance, and what happens if you get it wrong.",
 "body_ar": [
  "<p>الخلوص هو المسافة الصغيرة بين الكرات والمسار. الخلوص العادي (CN) مناسب لأغلب الحالات. <b>C3</b> أكبر شوية وبيختار في حالات معينة:</p>",
  "<ul><li>حرارة تشغيل عالية بتوسّع المعدن.</li><li>تداخل قوي (interference fit) على العمود أو الجسم، بيضغط الحلقة الداخلية.</li><li>سرعات عالية أو أحمال مع تغيّر في درجة الحرارة.</li></ul>",
  "<p>الخلوص الأكبر بيمنع البيللي من إنه «يزنق» لما يسخن. لكن خلوص زيادة في تطبيق مش محتاجه بيزوّد الاهتزاز والصوت.</p>",
  "<p>لو بتستبدل بيللي موجود: اقرأ الرقم القديم — لو فيه C3، اطلب C3. لو مفيش، اطلب العادي.</p>"
 ],
 "body_en": [
  "<p>Clearance is the small gap between the rolling elements and the raceway. Normal clearance (CN) suits most applications. <b>C3</b> is larger and is chosen for:</p>",
  "<ul><li>High operating temperature, where metal expands.</li><li>Heavy interference fits that squeeze the inner ring.</li><li>High speed, or loads combined with temperature swings.</li></ul>",
  "<p>Extra clearance stops the bearing from binding as it heats. But extra clearance in an application that does not need it adds vibration and noise.</p>",
  "<p>When replacing an existing part: read the old number. If it says C3, order C3. If it does not, order normal.</p>"
 ]
},
{
 "slug": "fit-a-bearing",
 "title_ar": "إزاي تركّب بيللي من غير ما تتلفه",
 "title_en": "How to fit a bearing without damaging it",
 "desc_ar": "الضغط على الحلقة الصح، تسخين معتدل، وممنوع الطرق بالمطرقة.",
 "desc_en": "Press on the right ring, heat gently, and never hammer it in.",
 "body_ar": [
  "<p>نسبة كبيرة من البيللي اللي بتفشل بدري بتفشل بسبب التركيب، مش التصنيع.</p>",
  "<h3>قواعد التركيب</h3>",
  "<ul><li><b>اضغط على الحلقة اللي بتتحرك معاك</b>: لو بتركّب على عمود، اضغط على الحلقة الداخلية. لو بتركّب في جسم، اضغط على الحلقة الخارجية. الضغط على الحلقة الغلط بينقل الحمل عبر الكرات وبيخبط المسار.</li>"
  "<li><b>استخدم أنبوبة أو سوكيت بمقاس الحلقة</b>، مش مطرقة مباشرة.</li>"
  "<li><b>التسخين</b>: لو محتاج، سخّن البيللي في زيت أو فرن على ٨٠–١٠٠°م. ماتستخدمش لهب مباشر.</li>"
  "<li><b>نظّف العمود</b> من أي نتوء أو صدأ قبل التركيب، وافحص الميل.</li>"
  "<li><b>ماتضربش على القفص أو السيل</b> أبدًا.</li></ul>",
  "<p>بعد التركيب: لفّه بإيدك — لازم يلف ناعم من غير خشونة. لو فيه خشونة، الحلقة مش مستقيمة أو فيه تراب.</p>"
 ],
 "body_en": [
  "<p>Most early bearing failures come from installation, not from manufacturing.</p>",
  "<h3>Fitting rules</h3>",
  "<ul><li><b>Press on the ring that moves with the load path</b>: shaft fit, press the inner ring; housing fit, press the outer ring. Pressing the wrong ring sends the load through the balls and dents the raceway.</li>"
  "<li><b>Use a tube or socket that matches the ring</b>, never a bare hammer.</li>"
  "<li><b>Heating</b>: if needed, warm it in oil or an oven at 80–100 °C. No open flame.</li>"
  "<li><b>Clean the shaft</b> of burrs and rust, and check for out-of-round.</li>"
  "<li><b>Never strike the cage or the seal.</b></li></ul>",
  "<p>After fitting, spin it by hand: it must turn smooth with no roughness. Roughness means it is not square or dirt is inside.</p>"
 ]
},
{
 "slug": "greasing-bearings",
 "title_ar": "تشحيم البيللي: قد إيه ومتى",
 "title_en": "Greasing bearings: how much and how often",
 "desc_ar": "الشحم الزيادة بيسخّن البيللي زي نقصه. القواعد العملية للتشحيم.",
 "desc_en": "Too much grease heats a bearing as surely as too little. Practical rules.",
 "body_ar": [
  "<p>البيللي المغلق (2RS/ZZ) جاي مشحّم من المصنع لعمره التشغيلي في أغلب الاستخدامات، ومش محتاج تشحيم إضافي.</p>",
  "<p>البيللي المفتوح (من غير سيل) محتاج شحم دوري. القاعدة العامة: املا من ٢٥٪ لـ٣٥٪ من الفراغ الحر — مش أكتر. الفراغ الزايد شحم بيخلق تقليب وحرارة، والحرارة بتقصّر العمر.</p>",
  "<h3>علامات إن التشحيم غلط</h3>",
  "<ul><li>شحم متسرب من السيل: زيادة.</li><li>شحم أسود وريح محروق: حرارة أو نوع شحم غلط.</li><li>صوت جاف معدني: نقص.</li></ul>",
  "<p>استخدم شحم متوافق مع الشحم القديم. خلط أنواع مش متوافقة بيخلي الشحم يسيّل ويتسرب.</p>"
 ],
 "body_en": [
  "<p>A sealed bearing (2RS/ZZ) arrives greased for life in most applications and needs no extra lubrication.</p>",
  "<p>An open bearing needs periodic grease. Rule of thumb: fill 25–35% of the free space, not more. Excess grease churns, heats, and heat shortens life.</p>",
  "<h3>Signs the greasing is wrong</h3>",
  "<ul><li>Grease weeping from the seal: too much.</li><li>Black grease with a burnt smell: heat, or the wrong grease type.</li><li>Dry metallic noise: too little.</li></ul>",
  "<p>Use grease compatible with what is already inside. Mixing incompatible types makes the grease bleed and leak.</p>"
 ]
},
{
 "slug": "choose-v-belt",
 "title_ar": "إزاي تختار سير V: المقطع والطول",
 "title_en": "Choosing a V-belt: section and length",
 "desc_ar": "A وB وSPZ وSPA: الفرق، وإزاي تقرأ الطول وتختار البديل.",
 "desc_en": "A, B, SPZ, SPA: the difference, how to read the length, and how to cross-reference.",
 "body_ar": [
  "<p>سير V بيتعرّف بحاجتين: <b>المقطع</b> (شكل المقطع العرضي) و<b>الطول</b>.</p>",
  "<h3>المقاطع الشائعة</h3>",
  "<table class=\"specs\"><tr><th>المقطع</th><th>العرض × الارتفاع (مم)</th><th>الاستخدام</th></tr>"
  "<tr><td><span dir=\"ltr\">Z / SPZ</span></td><td><span dir=\"ltr\">10 × 6 / 9.7 × 8</span></td><td>أحمال خفيفة، سرعات عالية</td></tr>"
  "<tr><td><span dir=\"ltr\">A / SPA</span></td><td><span dir=\"ltr\">13 × 8 / 12.7 × 10</span></td><td>الاستخدام العام</td></tr>"
  "<tr><td><span dir=\"ltr\">B / SPB</span></td><td><span dir=\"ltr\">17 × 11 / 16.3 × 13</span></td><td>أحمال متوسطة وتقيلة</td></tr></table>",
  "<p>الطول بيتكتب بطريقتين: <b>Li</b> (الطول الداخلي) و<b>Lw/Ld</b> (الطول على خط المنتصف). نفس السير بيبقى له رقمين مختلفين — وده أشهر سبب لشراء سير غلط.</p>",
  "<h3>البدائل</h3>",
  "<p>لو الرقم مش متوفر، السير بيتبدل بالطول والمقطع مش بالماركة. مثال: A40 من ماركة تانية بنفس المقطع والطول بيشتغل. لو الطول مش موجود بالظبط، أقرب طول أعلى بسيط أفضل من أقصر.</p>",
  "<p>السير المسنن (cogged) بيشتغل على نفس البكرات وبيقلل الحرارة في السرعات العالية.</p>"
 ],
 "body_en": [
  "<p>A V-belt is defined by two things: its <b>section</b> and its <b>length</b>.</p>",
  "<h3>Common sections</h3>",
  "<table class=\"specs\"><tr><th>Section</th><th>Width × height (mm)</th><th>Use</th></tr>"
  "<tr><td><span dir=\"ltr\">Z / SPZ</span></td><td><span dir=\"ltr\">10 × 6 / 9.7 × 8</span></td><td>Light loads, higher speed</td></tr>"
  "<tr><td><span dir=\"ltr\">A / SPA</span></td><td><span dir=\"ltr\">13 × 8 / 12.7 × 10</span></td><td>General purpose</td></tr>"
  "<tr><td><span dir=\"ltr\">B / SPB</span></td><td><span dir=\"ltr\">17 × 11 / 16.3 × 13</span></td><td>Medium and heavy loads</td></tr></table>",
  "<p>Length is written two ways: <b>Li</b> (inside length) and <b>Lw/Ld</b> (datum length). The same belt has two different numbers, which is the most common reason people buy the wrong one.</p>",
  "<h3>Cross-referencing</h3>",
  "<p>Belts interchange by section and length, not by brand: an A40 from another maker with the same section and length works. If the exact length is missing, the next length up is safer than a shorter one.</p>",
  "<p>A cogged belt runs on the same pulleys and runs cooler at speed.</p>"
 ]
},
{
 "slug": "timing-belt-basics",
 "title_ar": "السيور المسننة: الخطوة والمقاس",
 "title_en": "Timing belts: pitch and size",
 "desc_ar": "إزاي تقرأ رقم سير مسنن مثل 800-8M-30 وHTD.",
 "desc_en": "How to read a timing belt number such as 800-8M-30.",
 "body_ar": [
  "<p>السير المسنن بينقل الحركة بدقة من غير انزلاق، عشان كده بيتستخدم في ماكينات وطابعات وسيارات.</p>",
  "<h3>قراءة الرقم: 800-8M-30</h3>",
  "<ul><li><b>800</b> = الطول المحيطي بالمليمتر.</li><li><b>8M</b> = نوع السن: 8 مم خطوة، مقطع HTD.</li><li><b>30</b> = عرض السير 30 مم.</li></ul>",
  "<p>لو الرقم بصيغة تانية زي <b>HTD 5M 15</b>: الخطوة 5 مم، العرض 15 مم، والطول بيتكتب جنبهم (مثلاً 450 = 450 مم محيط).</p>",
  "<h3>قبل ما تطلب</h3>",
  "<ol><li>عدّ أسنان البكرة وقيس قطرها لو الرقم مش معاك.</li><li>تأكد من نوع السن (HTD أو GT أو T) — مش بيتخلطوا.</li><li>العرض لازم يطابق عرض البكرة، مش أوسع ولا أضيق.</li></ol>",
  "<p>السيور المسننة مش بتتشد زي الـV — الشد الزيادة بيحمّل على البيللي وبيقصّر عمر السير.</p>"
 ],
 "body_en": [
  "<p>A toothed belt transmits motion without slip, which is why it is used in machines, printers and engines.</p>",
  "<h3>Reading 800-8M-30</h3>",
  "<ul><li><b>800</b> = pitch length in millimetres.</li><li><b>8M</b> = tooth type: 8 mm pitch, HTD profile.</li><li><b>30</b> = belt width, 30 mm.</li></ul>",
  "<p>In the other style, <b>HTD 5M 15</b>: 5 mm pitch, 15 mm width, with the length stated separately (450 = 450 mm pitch length).</p>",
  "<h3>Before ordering</h3>",
  "<ol><li>Count pulley teeth and measure the pulley if you do not have the number.</li><li>Confirm the tooth profile (HTD, GT or T); they do not interchange.</li><li>The width must match the pulley exactly.</li></ol>",
  "<p>Timing belts are not tensioned like V-belts: overtightening loads the bearings and shortens belt life.</p>"
 ]
},
{
 "slug": "belt-tension",
 "title_ar": "شد السير: إزاي تعرف إنه مظبوط",
 "title_en": "Belt tension: how to know it is right",
 "desc_ar": "السير المشدود زيادة بيكسر البيللي، والمرتخي بيصرخ. الطريقة العملية.",
 "desc_en": "An over-tight belt kills bearings, a loose one slips. The practical test.",
 "body_ar": [
  "<p>شد السير غلط هو سبب من أكبر أسباب تلف البيللي — لأن الحمل الجانبي بينتقل للبيللي مباشرة.</p>",
  "<h3>اختبار بسيط</h3>",
  "<p>اضغط بإيدك على منتصف المسافة بين البكرتين. المفروض تنزل مسافة صغيرة (حوالي ١ سم لكل ١٠٠ سم من المسافة بين المراكز) وترجع. لو مش بتتحرك خالص = مشدود زيادة. لو بتتحرك بسهولة كبيرة = مرتخي.</p>",
  "<h3>علامات الشد الغلط</h3>",
  "<ul><li><b>زيادة</b>: صوت ونة من البيللي، سخونة في البكرة، تآكل سريع في الحواف.</li>"
  "<li><b>نقص</b>: صرير عند البدء، حرارة على السير نفسه، بلى غير متساوي.</li></ul>",
  "<p>بعد تركيب سير جديد، راجع الشد بعد أول يوم تشغيل — السيور بتتمدد شوية في البداية.</p>"
 ],
 "body_en": [
  "<p>Wrong belt tension is one of the biggest causes of bearing failure, because side load goes straight into the bearing.</p>",
  "<h3>A simple test</h3>",
  "<p>Press the belt at the midpoint between pulleys. It should deflect a little (roughly 1 cm per 100 cm of centre distance) and spring back. No movement at all means too tight; easy movement means too loose.</p>",
  "<h3>Signs of wrong tension</h3>",
  "<ul><li><b>Too tight</b>: humming from the bearing, hot pulley, fast edge wear.</li>"
  "<li><b>Too loose</b>: squeal on start-up, heat in the belt itself, uneven wear.</li></ul>",
  "<p>After fitting a new belt, recheck tension after the first day of running; belts stretch a little at first.</p>"
 ]
},
{
 "slug": "belt-failure-causes",
 "title_ar": "ليه السيور بتقطع بدري",
 "title_en": "Why belts fail early",
 "desc_ar": "أربع أسباب بتشرح أغلب حالات تلف السيور.",
 "desc_en": "Four causes explain most belt failures.",
 "body_ar": [
  "<p>السير مش بيموت من نفسه — بيموت من حاجة حواليه:</p>",
  "<ol><li><b>عدم استقامة البكرات</b>: لو البكرتين مش على خط واحد، السير بيحتك في جنب ويبوظ بسرعة.</li>"
  "<li><b>بكرة تالفة</b>: مجرى البكرة اللي بقى فيه صدأ أو تآكل بيقطع ظهر السير.</li>"
  "<li><b>شد زيادة</b>: حرارة وشد بيقصّروا العمر.</li>"
  "<li><b>زيت أو شحم على السير</b>: المطاط بيتحلل، والسير بيزحلق.</li></ol>",
  "<h3>قبل ما تغيّر السير</h3>",
  "<p>افحص البكرات بإيدك: مفيش نتوء، مفيش مجرى متآكل، والبكرتين على نفس الخط بمسطرة. لو غيرت السير من غير ما تصلّح السبب، السير الجديد هيموت بنفس الطريقة.</p>",
  "<p>واحتفظ بالسير القديم كمرجع للمقاس لحد ما تتأكد إن الجديد مظبوط.</p>"
 ],
 "body_en": [
  "<p>A belt does not die on its own; something around it kills it:</p>",
  "<ol><li><b>Misalignment</b>: if the pulleys are not on one line, the belt rubs one side and wears fast.</li>"
  "<li><b>Damaged pulley</b>: a rusty or worn groove cuts the belt back.</li>"
  "<li><b>Overtension</b>: heat and stretch shorten life.</li>"
  "<li><b>Oil or grease on the belt</b>: rubber degrades and the belt slips.</li></ol>",
  "<h3>Before replacing the belt</h3>",
  "<p>Check the pulleys by hand: no burrs, no worn groove, and both pulleys on one line against a straight edge. Replace the belt without fixing the cause and the new one dies the same way.</p>",
  "<p>Keep the old belt as a size reference until you have confirmed the new one fits.</p>"
 ]
},
{
 "slug": "housed-units",
 "title_ar": "وحدات المحامل UCP: إمتى تغيّر الوحدة كلها",
 "title_en": "Housed bearing units: when to replace the whole unit",
 "desc_ar": "UCP وUCF: البيللي جوه الوحدة مش دايمًا بيتغير لوحده.",
 "desc_en": "UCP and UCF units: the insert bearing is not always a separate swap.",
 "body_ar": [
  "<p>وحدات المحامل (UCP بمسمارين، UCF بأربع مسامير) بتستخدم في السيور والناقلات لأنها سهلة التركيب وبتستحمل الميل البسيط.</p>",
  "<h3>الوحدة بتتكوّن من</h3>",
  "<ul><li><b>بيللي إدراجي</b> (insert bearing) بحلقة تثبيت.</li><li><b>جسم من الحديد الزهر</b> فيه فتحات المسامير.</li></ul>",
  "<p>في معظم الحالات البيللي الإدراجي بيتغير لوحده والجسم يفضل. لكن لو الجسم اتشرخ أو فتحة العمود اتوسّعت أو المسامير بقت مش ثابتة، غيّر الوحدة كلها.</p>",
  "<h3>علامات إن الجسم نفسه تعبان</h3>",
  "<ul><li>شرخ في الجسم.</li><li>البيللي بيلف جوه الجسم (اتوسّع).</li><li>صدا نافذ في مكان التثبيت.</li></ul>",
  "<p>لما تطلب بديل، اكتب رقم الوحدة كامل (مثلاً UCP205) وقطر العمود — 205 معناها عمود 25 مم.</p>"
 ],
 "body_en": [
  "<p>Housed units (UCP two-bolt, UCF four-bolt) are used on conveyors and belt drives because they mount easily and tolerate slight misalignment.</p>",
  "<h3>The unit is two parts</h3>",
  "<ul><li>An <b>insert bearing</b> with a locking collar or set screws.</li><li>A <b>cast iron housing</b> with mounting holes.</li></ul>",
  "<p>In most cases the insert bearing is replaced on its own and the housing stays. But if the housing is cracked, the seat is worn, or the bolts no longer hold, replace the whole unit.</p>",
  "<h3>Signs the housing is finished</h3>",
  "<ul><li>A crack in the casting.</li><li>The bearing spins inside the housing.</li><li>Rust through the mounting seat.</li></ul>",
  "<p>When ordering, quote the full unit number (for example UCP205) and the shaft size: 205 means a 25 mm shaft.</p>"
 ]
},
{
 "slug": "genuine-vs-copy",
 "title_ar": "إزاي تفرّق البيللي الأصلي من المقلد",
 "title_en": "Telling a genuine bearing from a copy",
 "desc_ar": "علامات على العلبة والقطعة نفسها بتفرّق بين الأصلي والتقليد.",
 "desc_en": "Packaging and part markings that separate genuine parts from copies.",
 "body_ar": [
  "<p>البيللي المقلد بيبان أرخص، لكن عمره أقصر بكتير وبيبوّظ العمود معاه. علامات عملية:</p>",
  "<ul><li><b>العلبة</b>: طباعة واضحة، رقم قطعة ومقاس مطابقين للقطعة، وباركود سليم. العلبة المقلدة غالبًا خطها مش نضيف والورق رخيص.</li>"
  "<li><b>حفر الرقم على البيللي</b>: الأصلي محفور بدقة وثابت العمق. التقليد أحيانًا مطبوع أو محفور بميل.</li>"
  "<li><b>السيل</b>: المطاط في الأصلي مرن ومستوي. التقليد بيبقى أصلب وبيلف مع الحلقة الداخلية.</li>"
  "<li><b>الوزن</b>: فرق وزن واضح عن قطعة أصلية بنفس المقاس مؤشر خطر.</li>"
  "<li><b>السعر</b>: سعر أقل بكتير من السوق لماركة معروفة مش «عرض»، ده إنذار.</li></ul>",
  "<p>احنا بنبيع من مخازن موردين أوروبيين معروفين، وكل قطعة بتيجي في علبتها الأصلية برقمها. لو القطعة وصلت ورقمها مش مطابق للي طلبته، بنستبدلها.</p>"
 ],
 "body_en": [
  "<p>A counterfeit bearing looks cheaper until it fails early and damages the shaft. Practical checks:</p>",
  "<ul><li><b>Box</b>: crisp printing, part number and size matching the part, a working barcode. Copies usually show poor print and cheap board.</li>"
  "<li><b>Marking on the part</b>: genuine marks are etched evenly at a consistent depth; copies are often printed or etched unevenly.</li>"
  "<li><b>Seal</b>: genuine rubber is flexible and flat. Copies feel stiff and can turn with the inner ring.</li>"
  "<li><b>Weight</b>: a clear weight difference against a known genuine part of the same size is a warning.</li>"
  "<li><b>Price</b>: far below market for a known brand is not a bargain.</li></ul>",
  "<p>We ship from established European supplier warehouses, and every part arrives in its original box with its original number. If what arrives does not match the number you ordered, we replace it.</p>"
 ]
},
{
 "slug": "when-to-replace",
 "title_ar": "إمتى تغيّر البيللي: وقاية أرخص من التصليح",
 "title_en": "When to replace a bearing: prevention is cheaper",
 "desc_ar": "خطة استبدال دوري بتوفر عليك وقفات مفاجئة.",
 "desc_en": "A planned replacement routine beats an unplanned stop.",
 "body_ar": [
  "<p>أغلب الورش بتغيّر البيللي لما يبوظ. المصانع بتغيّره قبل ما يبوظ — والفرق في التكلفة كبير.</p>",
  "<h3>خطة بسيطة</h3>",
  "<ul><li><b>سجّل تاريخ التركيب</b> على الجهاز أو في ورقة قريبة.</li><li><b>افحص كل شهر</b>: حرارة، صوت، اهتزاز. دقيقتين بالجهاز.</li><li><b>غيّر في وقت الوقفة المخططة</b> لو ظهرت أي علامة، أو حسب توصية المصنع لعدد الساعات.</li><li><b>خزّن قطعة احتياطية</b> من المقاسات الحرجة — سعرها أرخص من ساعة وقفة.</li></ul>",
  "<p>البيللي الرخيص اللي بيموت بدري بيكلّف أكتر من البيللي الجيد اللي بيعيش: الفرق مش في سعر القطعة، الفرق في الوقفة والعمود.</p>"
 ],
 "body_en": [
  "<p>Most workshops replace bearings when they fail. Plants replace them before they do, and the cost difference is large.</p>",
  "<h3>A simple routine</h3>",
  "<ul><li><b>Record the fitting date</b> on the machine or a sheet nearby.</li><li><b>Check monthly</b>: heat, noise, vibration. Two minutes per machine.</li><li><b>Replace at a planned stop</b> when any sign appears, or at the maker's running-hour recommendation.</li><li><b>Keep one spare</b> of the critical sizes; it costs less than an hour of downtime.</li></ul>",
  "<p>A cheap bearing that dies early costs more than a good one: the difference is not the part price, it is the stop and the shaft.</p>"
 ]
},
]
