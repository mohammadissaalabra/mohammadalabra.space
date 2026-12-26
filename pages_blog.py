# -*- coding: utf-8 -*-
"""Writing (blog) pages for mohammadalabra.space. Each article keeps the
language it was written in; the two index pages list all of them and mark
the language, so nothing is machine-translated. Run generate.py."""
from shell import *

BLOG_CSS = r"""
/* ---------- writing ---------- */
.postlist{list-style:none;padding:0;margin:34px 0 0;border-top:1px solid var(--line)}
.postlist li{border-bottom:1px solid var(--line)}
.postlist a{display:block;padding:22px 0;color:inherit}
.postlist a:hover{text-decoration:none}
.postlist a:hover h3{color:var(--accent)}
.postlist .meta{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:0 0 7px;
font-family:var(--mono);font-size:.71rem;letter-spacing:.06em;text-transform:uppercase;color:var(--muted)}
.postlist .lg{border:1px solid var(--line);border-radius:5px;padding:1px 7px;color:var(--accent)}
.postlist h3{font-size:1.16rem;margin-bottom:6px}
.postlist p{font-size:.93rem;color:var(--ink2);margin:0;max-width:72ch}
.postlist li[lang="ar"] .meta,.postlist li[lang="ar"] h3,.postlist li[lang="ar"] p{direction:rtl;text-align:right}
.postlist li[lang="ar"] h3{font-family:var(--sans);font-weight:800;line-height:1.5}.postlist li[lang="en"] .meta,.postlist li[lang="en"] h3,.postlist li[lang="en"] p{direction:ltr;text-align:left}.next a[dir="ltr"]{direction:ltr;text-align:left}.next a[dir="rtl"]{direction:rtl;text-align:right}

.post{max-width:72ch;margin:0 auto}
.post h2{font-size:clamp(1.3rem,3.4vw,1.72rem);margin:36px 0 12px}
.post h3{font-size:1.1rem;margin:26px 0 9px}
.post p{font-size:1.045rem;color:var(--ink2)}
.post ul,.post ol{color:var(--ink2);padding-left:1.25em;margin:0 0 1.05em}
.post li{margin-bottom:9px;font-size:1.03rem}
.post blockquote{margin:24px 0;padding:2px 0 2px 18px;border-left:3px solid var(--accent2);
font-family:var(--serif);font-size:1.12rem;color:var(--ink)}
.post .lead{font-size:1.14rem;color:var(--ink);font-family:var(--serif);line-height:1.6}
.post table{border-collapse:collapse;width:100%;margin:0 0 1.2em;font-size:.95rem}
.post th,.post td{border:1px solid var(--line);padding:9px 11px;text-align:left;vertical-align:top}
.post th{background:var(--sand);font-size:.8rem;letter-spacing:.05em;text-transform:uppercase;color:var(--ink2)}
.post code{font-family:var(--mono);font-size:.9em;background:var(--sand);
border:1px solid var(--line);border-radius:5px;padding:1px 5px}
.post .pullnum{display:grid;gap:1px;background:var(--line);border:1px solid var(--line);
border-radius:14px;overflow:hidden;margin:26px 0;grid-template-columns:repeat(auto-fit,minmax(160px,1fr))}
.post .pullnum div{background:var(--surface);padding:17px 19px}
.post .pullnum b{display:block;font-family:var(--serif);font-size:1.5rem;color:var(--accent);line-height:1.2}
.post .pullnum span{font-size:.83rem;color:var(--muted)}
.postmeta{display:flex;flex-wrap:wrap;gap:12px;align-items:center;margin:0 0 14px;
font-family:var(--mono);font-size:.73rem;letter-spacing:.07em;text-transform:uppercase;color:#7fdcc0}
.posttags{display:flex;flex-wrap:wrap;gap:7px;list-style:none;padding:0;margin:34px 0 0}
.posttags li{font-size:.79rem;color:var(--ink2);background:var(--sand);
border:1px solid var(--line);padding:4px 11px;border-radius:999px}
.backlink{display:inline-block;margin-top:30px;font-size:.92rem}
.ar .post{text-align:right}
.ar .post ul,.ar .post ol{padding-right:1.25em;padding-left:0}
.ar .post blockquote{border-left:0;border-right:3px solid var(--accent2);padding:2px 18px 2px 0;font-family:var(--sans)}
.ar .post .lead{font-family:var(--sans);font-weight:600}
.ar .post th,.ar .post td{text-align:right}
.ar .postmeta{direction:rtl}
"""

AUTHOR_LD = {"@type": "Person", "@id": BASE + "/#person", "name": "Mohammad Alabra"}
PUBLISHER_LD = {"@type": "Organization", "@id": BASE + "/#raiottech", "name": "RAIOTTECH"}

POSTS = []

POSTS.append(dict(
slug="llm-on-cpu.html", lang="ar", date="2026-11-24", mins=7,
title="شغّلنا نموذجاً لغوياً بـ 36 مليار معامل على معالج عادي — بلا كرت رسومات واحد",
dek="تجربة فعلية على خادم بلا GPU: الأرقام التي خرجنا بها، وثلاث نتائج فاجأتنا، والجزء الذي فشل.",
tags=["الذكاء الاصطناعي","النماذج اللغوية","اللغة العربية","السيادة الرقمية","MoE"],
body="""
<p class="lead">لم تكن تجربة نظرية. خادم بـ 16 نواة من فئة AMD EPYC، و62 جيجابايت ذاكرة، ولا كرت رسومات إطلاقاً. والسؤال: هل يمكن تشغيل نموذج لغوي جادّ على هذا وحده؟</p>

<p>النتيجة المختصرة: نعم. حصلنا على <strong>15.4 رمزاً في الثانية</strong> للتوليد، و<strong>46 رمزاً في الثانية</strong> لمعالجة السؤال — باستخدام ثماني أنوية فقط من الستّ عشرة المتاحة.</p>

<div class="pullnum">
<div><b>36B</b><span>حجم النموذج بالمعاملات</span></div>
<div><b>15.4</b><span>رمز/ثانية للتوليد</span></div>
<div><b>46</b><span>رمز/ثانية لمعالجة السؤال</span></div>
<div><b>0</b><span>كروت رسومات</span></div>
</div>

<h2>كيف يمكن لهذا أن ينجح أصلاً؟</h2>
<p>ثلاثة أسباب، وكلّها معماريّة لا سحرية:</p>
<ul>
<li><strong>بنية خليط الخبراء (MoE).</strong> النموذج يحوي 36 مليار معامل، لكنه لا يُفعّل سوى أربعة مليارات تقريباً لكل كلمة. فالتكلفة الحسابية الفعلية أقرب إلى نموذج صغير، بينما تبقى سعة المعرفة سعة نموذج كبير.</li>
<li><strong>التكميم إلى أربع بتّات.</strong> يقلّص الحجم من نحو 75 جيجابايت إلى 21 جيجابايت، فيصبح النموذج قابلاً للتحميل في ذاكرة خادم اعتيادي بدل أن يتطلّب عتاداً متخصصاً.</li>
<li><strong>التشغيل المحلي الكامل.</strong> لا يغادر أي نص الخادم. وهذه ليست ميزة أداء، بل ميزة حوكمة: البيانات الحسّاسة لا تخرج من محيط المؤسسة أصلاً.</li>
</ul>

<h2>ثلاث نتائج فاجأتنا</h2>

<h3>١. حجم الملف ليس مؤشر السرعة</h3>
<p>نموذج الثلاثين ملياراً بـ «الخبراء» جاء أسرع من نموذج كثيف بأربعة عشر ملياراً — رغم أن الأخير نصف حجمه. من يشتري بالحجم وحده يشتري الرقم الخطأ. المهم هو عدد المعاملات المُفعَّلة لكل رمز، لا عدد المعاملات المخزَّنة على القرص.</p>

<h3>٢. العنق الزجاجي هو الذاكرة، لا المعالج</h3>
<p>التوليد يتشبّع عند أربع أنوية. زيادة الأنوية بعد ذلك لا تضيف سرعة تُذكر، لأن الحدّ ليس قدرة الحساب بل عرض نطاق الذاكرة. عملياً: نحصل على السرعة الكاملة بربع الخادم — وهذا يغيّر حسبة التكلفة كلياً حين تخطّط للسعة.</p>

<h3>٣. النماذج العربية المتخصصة تتفوّق حيث يهمّ فعلاً</h3>
<p>اختبرنا نموذجاً عالمياً متعدد اللغات مقابل نموذج عربي المنشأ. في الاستدلال الرياضي تعادلا تماماً. ثم سألناهما سؤال إعراب:</p>
<blockquote>«اشتريتُ عشرين كتاباً» — ما نوع «كتاباً»؟</blockquote>
<p>أجاب العالمي: مفعول به. وهذا خطأ. وأجاب العربي: تمييز، لأن الاسم بعد الأعداد من 11 إلى 99 يُعرب تمييزاً منصوباً. وهذا صحيح.</p>
<p>كرّرنا الاختبار. أخطأ النموذج العالمي ثلاثاً من ثلاث، وبالخطأ نفسه في كل مرة. والأخطر من الخطأ نفسه أن تعليلاته كانت خاطئة حتى حين يصيب التصنيف — أي أنه يصل إلى الجواب الصحيح أحياناً لسبب غير صحيح، وهذا أسوأ ما يمكن أن يُبنى عليه نظام إنتاجي.</p>
<p>الدرس: الطلاقة اللغوية شيء، والمعرفة اللغوية الواصفة شيء آخر. ولا يوجد معيار عالمي سيخبرك بهذا — عليك أن تختبر مهمّتك أنت.</p>

<h2>والجزء الذي فشل</h2>
<p>بكل صراحة، جزء من التجربة لم ينجح. جرّبنا نماذج 1.58 بت، وعالجنا ستة أعطال في البناء، ووصّلنا كوداً ناقصاً في المستودع الرسمي — ثم اكتشفنا أن مسار تحويل الأوزان نفسه معطوب. نكتب هذا لأن الفشل جزء من التقييم، وأي تقرير تجربة لا يذكر ما لم ينجح هو تقرير تسويقي لا تقرير هندسي.</p>

<h2>الخلاصة العملية</h2>
<p>لا تحتاج كرت رسومات لتبدأ. تحتاج ذاكرة كافية، واختياراً ذكياً للبنية، واختباراً على مهمّتك الحقيقية لا على معيار عام. السيادة على بياناتك لم تعد تتطلب ميزانية ضخمة — تتطلّب قرارات هندسية صحيحة.</p>
"""))

POSTS.append(dict(
slug="ai-accountability.html", lang="ar", date="2026-12-18", mins=4,
title="أكثر مشاريع الذكاء الاصطناعي في المنطقة لا تفشل لأسباب تقنية",
dek="تفشل لأن أحداً لم يسأل: من يتحمّل المسؤولية حين يخطئ النظام؟ وثلاثة أسطر تُكتب في العقد قبل التطوير.",
tags=["حوكمة الذكاء الاصطناعي","التحول الرقمي","إدارة المشاريع"],
body="""
<p class="lead">في عشرين سنة من تسليم الأنظمة، رأيت هذا النمط يتكرّر أكثر من أي نمط آخر: المشروع لا يسقط على عقبة تقنية، بل على سؤال لم يسأله أحد في البداية.</p>

<p>نموذج بدقة 92% يدخل التشغيل. الأرقام جيدة، والعرض التقديمي أقنع الجميع. ثم تأتي أول حالة من الـ 8% الباقية — ولا يوجد إجراء مكتوب لما يحدث بعدها. من يُبلَّغ؟ من يقرّر؟ من يتحمّل النتيجة إن كان القرار خاطئاً؟</p>

<p>فيتوقّف النظام عن الاستخدام خلال شهر. لا لأنه سيّئ، بل لأن أحداً لا يجرؤ على الاعتماد عليه.</p>

<h2>الحل ليس نموذجاً أدقّ</h2>
<p>رفع الدقة من 92% إلى 94% لا يحلّ شيئاً، لأن المشكلة ليست في الاثنين بالمئة. المشكلة أن المؤسسة لم تقرّر ما تفعله حين يخطئ النظام — وهي ستخطئ، مهما بلغت دقّتها.</p>

<p>ما يحلّ المشكلة ثلاثة أسطر تُكتب في العقد، قبل كتابة سطر واحد من الكود:</p>
<ul>
<li><strong>ما القرارات التي يتّخذها النظام وحده؟</strong> حدّدها بالاسم، لا بالوصف العام.</li>
<li><strong>ما القرارات التي تُرفع لإنسان دائماً؟</strong> دائماً تعني دائماً، بلا استثناء مبنيّ على درجة ثقة.</li>
<li><strong>من هذا الإنسان، بالاسم الوظيفي؟</strong> لا «الفريق المختص» ولا «الإدارة المعنية». مسمّى وظيفي واحد يتحمّل المسؤولية.</li>
</ul>

<h2>لماذا تُكتب قبل التطوير لا بعده</h2>
<p>لأنها تغيّر التصميم. نظام يعرف مسبقاً أن فئة معيّنة من القرارات سترتفع إلى إنسان يُبنى بواجهة مراجعة وسجلّ تدقيق ومسار تصعيد. ونظام يُبنى أولاً ثم يُسأل عن المسؤولية لاحقاً يُرقَّع بواجهة مراجعة ملحقة لا يستخدمها أحد.</p>

<p>المشاريع التي كتبت هذه الأسطر قبل التطوير هي التي ما زالت تعمل. وهذه ملاحظة متكرّرة بما يكفي لأعدّها قاعدة، لا صدفة.</p>
"""))

POSTS.append(dict(
slug="camera-reality.html", lang="ar", date="2026-12-21", mins=4,
title="أسوأ خطأ ارتكبته في مشروع رؤية حاسوبية: صدّقت نسبة الدقة على مجموعة الاختبار",
dek="النموذج لا يرى العالم، بل يرى ما ترسله إليه العدسة. درس كلّف شهرين من إعادة العمل.",
tags=["الرؤية الحاسوبية","الذكاء الاصطناعي","هندسة الأنظمة"],
body="""
<p class="lead">النظام كان يكشف الأحداث بدقة عالية في المختبر. ثم دخل التشغيل الفعلي، فهبط أداؤه بشدّة.</p>

<p>السبب لم يكن النموذج. كانت الكاميرات في المختبر بزاوية وارتفاع مثاليين. وفي الموقع الحقيقي كانت مثبَّتة حيث سمحت الأسقف والكهرباء قبل عشر سنوات — لا حيث يحتاجها نموذج رؤية حاسوبية.</p>

<h2>ما الذي تغيّر فعلياً بين المختبر والموقع؟</h2>
<p>لا شيء في الكود. كل شيء في المدخلات:</p>
<ul>
<li><strong>الزاوية.</strong> كاميرا مثبّتة عالياً وبميل حادّ ترى الأجساد مختزلة، وتخفي بالضبط الحركة التي دُرِّب النموذج على كشفها.</li>
<li><strong>الإضاءة.</strong> ضوء النهار المتغيّر، والانعكاسات، والمناطق المظلمة تحت الأسقف المنخفضة — كلّها غائبة عن أي مجموعة اختبار نظيفة.</li>
<li><strong>موضع التركيب.</strong> يُختار عادةً بحسب ما تسمح به البنية القائمة: مسار الكهرباء، وشكل السقف، وما كان متاحاً يوم التركيب.</li>
</ul>

<h2>الدرس</h2>
<blockquote>النموذج لا يرى العالم، بل يرى ما ترسله إليه العدسة.</blockquote>

<p>نسبة الدقة على مجموعة اختبار هي قياس لأداء النموذج على بيانات تشبه بياناتك المختارة. وهي ليست قياساً لأدائه في مبناك.</p>

<h2>ما صرت أفعله الآن</h2>
<ul>
<li>أبدأ كل مشروع رؤية بجولة ميدانية ومسح لزوايا الكاميرات والإضاءة — قبل كتابة سطر واحد من الكود.</li>
<li>أدرّب على لقطات من الكاميرات الفعلية، لا على مجموعات عامة.</li>
<li>أعدّ أي رقم دقّة لم يُقَس على كاميرا الموقع رقماً غير موجود.</li>
</ul>

<p>تكلفة هذا الدرس كانت شهرين من إعادة العمل. وهو أرخص درس دفعت ثمنه مرّة واحدة.</p>
"""))

POSTS.append(dict(
slug="poc-risk.html", lang="ar", date="2026-12-24", mins=3,
title="الـ POC الناجح أخطر من الـ POC الفاشل",
dek="الفاشل ينتهي ويرتاح الجميع. الناجح يخلق توقّعاً بأن المشروع الكامل نسخة أكبر منه — وهذا غير صحيح.",
tags=["إدارة المشاريع","الذكاء الاصطناعي","التحول الرقمي"],
body="""
<p class="lead">الـ POC الفاشل ينتهي ويرتاح الجميع. أمّا الناجح فيخلق توقّعاً بأن المشروع الكامل سيكون نسخة أكبر منه. وهذا غير صحيح أبداً.</p>

<h2>لماذا لا يتمدّد الـ POC</h2>
<p>الـ POC يجري في ظروف مختارة بعناية، والمشروع الكامل عكسها في أربعة أمور معاً:</p>
<table>
<tr><th>في الـ POC</th><th>في المشروع الكامل</th></tr>
<tr><td>بيانات منتقاة ونظيفة</td><td>بيانات الإنتاج بكل ما فيها</td></tr>
<tr><td>موقع واحد</td><td>مواقع متعدّدة بظروف مختلفة</td></tr>
<tr><td>فريق منتبه ومتفرّغ</td><td>مستخدمون مشغولون بعملهم الأصلي</td></tr>
<tr><td>بلا تكامل مع الأنظمة القديمة</td><td>التكامل هو أصعب جزء في المشروع</td></tr>
</table>

<p>كلّ عمود من هذه الأربعة يضيف تكلفة ومخاطرة لم يقِسها الـ POC. والعميل الذي رأى النتيجة الجميلة لا يرى أياً منها، إلا إن أريتَه إيّاها.</p>

<h2>ما أكتبه في أول صفحة من تقرير الـ POC</h2>
<p>حين سلّمت POC ناجحاً، أوّل ما كتبته في التقرير لم يكن النتائج. كان قائمة بكل ما تجنّبناه عمداً، وما سيكلّفه كل بند منها لاحقاً.</p>

<p>يبدو هذا كأنه إضعاف للعرض. وهو عكس ذلك تماماً: العميل الذي يكتشف هذه البنود بنفسه بعد ستة أشهر يشعر أنه خُدِع. والعميل الذي قرأها منك في اليوم الأول يعدّك الشخص الذي يقول له الحقيقة.</p>

<p>هذا ما يجعله يثق بك في المرحلة التالية. وهي المرحلة التي فيها الميزانية الحقيقية.</p>
"""))

POSTS.append(dict(
slug="arabic-architecture.html", lang="en", date="2026-12-22", mins=4,
title="Arabic is not a localisation task. It is an architecture decision.",
dek="Most Arabic-enabled systems are English systems with a translation layer bolted on. They break in the same three places every time.",
tags=["Arabic AI","Gulf Tech","AI Procurement","NLP"],
body="""
<p class="lead">Most &ldquo;Arabic-enabled&rdquo; systems I review are English systems with a translation layer bolted on. They break in the same three places every time &mdash; and none of those places show up in a demo.</p>

<h2>Where they break</h2>

<h3>1. Dialect</h3>
<p>A user types Gulf or Levantine Arabic. The system was tuned on Modern Standard Arabic. The gap between what people write and what the model was trained on is not a rounding error in this region; it is most of the traffic.</p>

<h3>2. Mixed script</h3>
<p>Real users write half Arabic, half English, inside one sentence. Product names, technical terms, place names and numbers arrive in Latin script in the middle of an Arabic clause. A pipeline that assumes one script per field will mis-tokenise, mis-segment, or silently drop part of the input.</p>

<h3>3. Right-to-left data</h3>
<p>This is the one that costs the most and is noticed the latest. Names, addresses and identifiers that <em>render</em> correctly but sort, match and deduplicate wrong. The screen looks right. The database is quietly wrong, and stays wrong until someone reconciles two systems and finds duplicate records that should have matched.</p>

<h2>Why a demo will not reveal any of this</h2>
<p>A demo runs on prepared input, in Modern Standard Arabic, with clean records, in a single script. All three failure modes need real traffic to appear. None of them show up in a demo. All of them show up in month two.</p>

<h2>What to ask before signing</h2>
<blockquote>Ask the vendor for a live test on your own dialect data before signing.</blockquote>
<p>Not a slide. Not a recorded walkthrough. Your own records, your own users' phrasing, run in front of you. The answer takes ten minutes and saves a year.</p>

<p>If the vendor cannot do that, you have learned something important for the price of a meeting.</p>
"""))

POSTS.append(dict(
slug="gulf-ai-2027.html", lang="en", date="2026-12-05", mins=3,
title="Five predictions for AI in the Gulf in 2027",
dek="Agents get org charts, Arabic-first becomes a procurement requirement, and power becomes the bottleneck. I will score myself publicly in twelve months.",
tags=["AI","Gulf Tech","Future of Work","Edge AI"],
body="""
<p class="lead">Five things I expect to be true about AI in the Gulf by the end of 2027. I will revisit this list in twelve months and score myself publicly.</p>

<h2>1. Agents get org charts</h2>
<p>Ministries will assign owners, scopes and KPIs to AI agents the way they do to staff. Not as a metaphor &mdash; as an entry in an actual accountability structure, because that is the only way an agent gets approved to act on anything that matters.</p>

<h2>2. Arabic-first AI becomes a procurement requirement</h2>
<p>Not a nice-to-have in the evaluation matrix, but a pass/fail line in the tender. Buyers have now been burned often enough by translation-layer systems to write the requirement explicitly.</p>

<h2>3. Edge AI booms in public safety</h2>
<p>Cameras and sensors that decide on-site, rather than streaming everything to a central system and waiting. Bandwidth, latency and data-residency pressure all push the same direction.</p>

<h2>4. Power becomes the AI bottleneck</h2>
<p>Cooling innovation will be as valuable as chips. The constraint on regional capacity stops being procurement of accelerators and starts being what the grid and the climate will support.</p>

<h2>5. The applied layer wins</h2>
<p>Value shifts from who owns GPUs to who solves specific problems. The compute is increasingly rentable by anyone; the domain knowledge, the data access and the deployment relationships are not.</p>

<p>Which one do you disagree with? The disagreements are the useful part &mdash; a prediction nobody argues with is usually just a description of the present.</p>
"""))

POSTS.append(dict(
slug="vendor-lock-in.html", lang="en", date="2026-11-28", mins=3,
title="Ask every AI vendor which open standards they support",
dek="The answer tells you how hard it will be to leave. Why portability belongs on your AI risk register.",
tags=["Open Source","Agentic AI","AI Procurement","Sovereign AI"],
body="""
<p class="lead">Good news for anyone worried about AI vendor lock-in: the Agentic AI Foundation has added four more projects &mdash; Anthropic's Agent Skills, OpenAI's Open Responses, Hugging Face's OpenEnv and Alibaba's OpenSandbox. It now hosts ten open projects.</p>

<h2>Why this matters here</h2>
<ul>
<li><strong>Agents built on open standards can move between models and clouds.</strong> The agent logic stops being a hostage to one provider's API shape.</li>
<li><strong>Sovereign AI strategies need portability, not one vendor's roadmap.</strong> A national strategy whose practical implementation can only run in one company's cloud is not sovereign in any meaningful sense.</li>
<li><strong>Shared evaluation environments make vendor claims testable.</strong> This is the quiet one. When everybody benchmarks in their own harness, no claim can be compared against another.</li>
</ul>

<h2>The question to put in the room</h2>
<blockquote>Which open standards do you support?</blockquote>
<p>Ask it of every AI vendor. The answer tells you how hard it will be to leave &mdash; and the hesitation before the answer tells you even more.</p>

<p>Lock-in rarely arrives as a decision. It arrives as an accumulation of small conveniences, each reasonable on its own, until the migration estimate is larger than the remaining contract. The moment to price it is before signing, not at renewal.</p>

<p>Is vendor lock-in on your AI risk register? If it is not a line item, it is an unpriced risk.</p>
"""))

MONTH_AR = ["كانون الثاني","شباط","آذار","نيسان","أيار","حزيران","تموز",
            "آب","أيلول","تشرين الأول","تشرين الثاني","كانون الأول"]
MONTH_EN = ["January","February","March","April","May","June","July",
            "August","September","October","November","December"]
RFC_MON = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]

def ymd(d):
    return int(d[:4]), int(d[5:7]), int(d[8:10])

def nicedate(d, ar=False):
    y, m, dd = ymd(d)
    return ("%d %s %d" % (dd, MONTH_AR[m-1], y)) if ar else ("%d %s %d" % (dd, MONTH_EN[m-1], y))

def rfc822(d):
    y, m, dd = ymd(d)
    return "%02d %s %d 09:00:00 +0000" % (dd, RFC_MON[m-1], y)

def post_ld(p):
    return {"@context":"https://schema.org","@type":"BlogPosting",
            "@id": BASE + "/" + p["slug"] + "#article",
            "headline": p["title"], "description": p["dek"],
            "inLanguage": "ar" if p["lang"] == "ar" else "en",
            "datePublished": p["date"], "dateModified": p["date"],
            "author": AUTHOR_LD, "publisher": PUBLISHER_LD,
            "keywords": ", ".join(p["tags"]),
            "mainEntityOfPage": {"@type":"WebPage","@id": BASE + "/" + p["slug"]},
            "isPartOf": {"@type":"Blog","@id": BASE + "/blog.html#blog",
                         "name": "Writing by Mohammad Alabra"},
            "image": BASE + "/img/portrait.webp"}

def listing(ar=False):
    rows = []
    for p in POSTS:
        pl = p["lang"]
        lbl = ("عربي" if pl == "ar" else "English") if ar else ("Arabic" if pl == "ar" else "English")
        mins = ("%d دقائق قراءة" % p["mins"]) if pl == "ar" else ("%d min read" % p["mins"])
        rows.append(
            '        <li lang="%s"%s><a href="%s">\n'
            '          <p class="meta"><span>%s</span><span class="lg">%s</span><span>%s</span></p>\n'
            '          <h3>%s</h3>\n          <p>%s</p>\n        </a></li>'
            % (pl, ' dir="rtl"' if pl == "ar" else ' dir="ltr"', p["slug"],
               nicedate(p["date"], pl == "ar"), lbl, mins, p["title"], p["dek"]))
    return "\n".join(rows)

BLOG_DESC_EN = ("Essays by Mohammad Alabra on Arabic-first AI, agentic systems, computer "
                "vision in the field, and how AI projects actually succeed or fail in the Gulf and Jordan.")
BLOG_DESC_AR = ("مقالات محمد العبره عن الذكاء الاصطناعي العربي أولاً، والأنظمة الوكيلة، "
                "والرؤية الحاسوبية في الميدان، ولماذا تنجح مشاريع الذكاء الاصطناعي أو تفشل في الخليج والأردن.")

BLOG_LD_EN = {"@context":"https://schema.org","@type":"Blog","@id":BASE+"/blog.html#blog",
              "name":"Writing by Mohammad Alabra","description":BLOG_DESC_EN,
              "inLanguage":["en","ar"],"url":BASE+"/blog.html","author":AUTHOR_LD,
              "publisher":PUBLISHER_LD,
              "blogPost":[{"@type":"BlogPosting","headline":p["title"],
                           "datePublished":p["date"],"url":BASE+"/"+p["slug"],
                           "inLanguage":"ar" if p["lang"]=="ar" else "en"} for p in POSTS]}

def build_index():
    write("blog.html", head("blog.html", "Writing | Mohammad Alabra", BLOG_DESC_EN,
                            extra_ld=BLOG_LD_EN) + nav("blog.html") + f'''<header class="phead">
  <div class="wrap">
    <p class="crumb"><a href="index.html">Home</a> / Writing</p>
    <h1>Writing</h1>
    <p>Notes from building AI and AIoT systems in Jordan and the Gulf &mdash; what held up in production, what did not, and what I would ask a vendor before signing. Articles appear in the language I wrote them in; nothing here is machine-translated.</p>
  </div>
</header>
<main id="main">
<section>
  <div class="wrap">
    <p class="sec-tag">{len(POSTS)} articles</p>
    <ul class="postlist">
{listing(False)}
    </ul>
    <p class="note">Also available as an <a href="feed.xml">RSS feed</a>, and in <a href="ar-blog.html" lang="ar" hreflang="ar">العربية</a>.</p>
  </div>
</section>
</main>
''' + FOOT)

    write("ar-blog.html", head("ar-blog.html", "مقالات | محمد العبره", BLOG_DESC_AR,
                               lang="ar", rtl=True) + nav("ar-blog.html", ar=True) + f'''<header class="phead">
  <div class="wrap">
    <p class="crumb"><a href="ar.html">الرئيسية</a> / مقالات</p>
    <h1>مقالات</h1>
    <p>ملاحظات من بناء أنظمة الذكاء الاصطناعي وإنترنت الأشياء في الأردن والخليج: ما صمد في التشغيل الفعلي، وما لم يصمد، وما الذي أسأله لأي مورّد قبل التوقيع. كل مقال منشور باللغة التي كُتب بها، ولا ترجمة آلية هنا.</p>
  </div>
</header>
<main id="main" class="ar">
<section>
  <div class="wrap">
    <p class="sec-tag">{len(POSTS)} مقالات</p>
    <ul class="postlist">
{listing(True)}
    </ul>
    <p class="note">متاحة أيضاً عبر <a href="feed.xml">تغذية RSS</a>، و<a href="blog.html" lang="en" hreflang="en">بالإنجليزية</a>.</p>
  </div>
</section>
</main>
''' + FOOT_AR)

def build_posts():
    for i, p in enumerate(POSTS):
        ar = p["lang"] == "ar"
        home = "ar.html" if ar else "index.html"
        idx = "ar-blog.html" if ar else "blog.html"
        tags = "\n".join('      <li>%s</li>' % t for t in p["tags"])
        meta = ('<span>%s</span><span>%d دقائق قراءة</span><span>محمد العبره</span>'
                % (nicedate(p["date"], True), p["mins"])) if ar else (
               '<span>%s</span><span>%d min read</span><span>Mohammad Alabra</span>'
                % (nicedate(p["date"]), p["mins"]))
        # two other articles to read next, preferring the same language
        others = [q for q in POSTS if q is not p and q["lang"] == p["lang"]]
        others += [q for q in POSTS if q is not p and q["lang"] != p["lang"]]
        nxt = "\n".join(
            '      <a href="%s" lang="%s"%s><b>%s</b><span>%s</span></a>'
            % (q["slug"], q["lang"], ' dir="rtl"' if q["lang"] == "ar" else ' dir="ltr"',
               q["title"], q["dek"])
            for q in others[:2])
        write(p["slug"],
              head(p["slug"], "%s | %s" % (p["title"], "محمد العبره" if ar else "Mohammad Alabra"),
                   p["dek"], extra_ld=post_ld(p), lang=p["lang"], rtl=ar)
              + nav(idx, ar=ar)
              + f'''<header class="phead">
  <div class="wrap">
    <p class="crumb"><a href="{home}">{"الرئيسية" if ar else "Home"}</a> / <a href="{idx}">{"مقالات" if ar else "Writing"}</a></p>
    <p class="postmeta">{meta}</p>
    <h1>{p["title"]}</h1>
    <p>{p["dek"]}</p>
  </div>
</header>
<main id="main"{' class="ar"' if ar else ''}>
<section>
  <div class="wrap">
    <article class="post">
{p["body"].strip()}
    </article>
    <div class="post">
    <ul class="posttags">
{tags}
    </ul>
    <p><a class="backlink" href="{idx}">{"&#8592; كل المقالات" if ar else "&#8592; All writing"}</a></p>
    </div>
  </div>
</section>
<section class="alt">
  <div class="wrap">
    <p class="sec-tag">{"اقرأ أيضاً" if ar else "Read next"}</p>
    <div class="next">
{nxt}
    </div>
  </div>
</section>
</main>
''' + (FOOT_AR if ar else FOOT))

def build_feed():
    items = []
    for p in POSTS:
        items.append(
            "  <item>\n"
            "    <title>%s</title>\n"
            "    <link>%s/%s</link>\n"
            "    <guid isPermaLink=\"true\">%s/%s</guid>\n"
            "    <description>%s</description>\n"
            "    <pubDate>%s</pubDate>\n"
            "    <dc:creator>Mohammad Alabra</dc:creator>\n"
            "    <dc:language>%s</dc:language>\n"
            "  </item>"
            % (esc(p["title"]), BASE, p["slug"], BASE, p["slug"], esc(p["dek"]),
               rfc822(p["date"]), p["lang"]))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"'
           ' xmlns:dc="http://purl.org/dc/elements/1.1/">\n'
           '<channel>\n'
           '  <title>Writing by Mohammad Alabra</title>\n'
           '  <link>%s/blog.html</link>\n'
           '  <atom:link href="%s/feed.xml" rel="self" type="application/rss+xml"/>\n'
           '  <description>%s</description>\n'
           '  <language>en</language>\n'
           '  <lastBuildDate>%s</lastBuildDate>\n'
           '%s\n'
           '</channel>\n</rss>\n'
           % (BASE, BASE, esc(BLOG_DESC_EN), rfc822(max(p["date"] for p in POSTS)),
              "\n".join(items)))
    with open(os.path.join(OUT, "feed.xml"), "w", encoding="utf-8") as f:
        f.write(xml)
    print("%-18s %6d bytes" % ("feed.xml", len(xml.encode())))

def esc(s):
    return (s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
             .replace('"', "&quot;"))

build_index()
build_posts()
build_feed()
