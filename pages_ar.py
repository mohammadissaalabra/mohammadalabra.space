# -*- coding: utf-8 -*-
"""الصفحات العربية لموقع mohammadalabra.space. يستوردها generate.py."""
import json
from shell import (head, nav, write, FOOT_AR, HERO_ART, BAND, BASE)


def phead_ar(crumb, h1, sub):
    return f'''<header class="phead ar">
  <div class="wrap">
    <p class="crumb"><a href="ar.html">الرئيسية</a> / {crumb}</p>
    <h1>{h1}</h1>
    <p>{sub}</p>
  </div>
</header>
'''


def next_ar(items):
    cards = "\n".join('      <a href="%s"><b>%s</b><span>%s</span></a>' % i for i in items)
    return f'''<section>
  <div class="wrap ar">
    <p class="sec-tag">تابع القراءة</p>
    <div class="next">
{cards}
    </div>
  </div>
</section>
'''


# ---------------------------------------------------------------- الرئيسية
home = head("ar.html",
  "محمد العبره — مهندس حلول وأنظمة ذكاء اصطناعي، عمّان، الأردن",
  "محمد العبره: مهندس حلول وأنظمة ذكاء اصطناعي، ومؤسس والرئيس التقني لشركة رمال للذكاء الاصطناعي وإنترنت الأشياء (RAIOTTECH) في عمّان — ذكاء اصطناعي وكيلي، وتحويل اللغة العربية إلى SQL، ورؤية حاسوبية، وإنترنت أشياء ذكي للأردن والخليج.",
  lang="ar", rtl=True)
home += nav("ar.html", ar=True)
home += '<header class="hero">\n' + HERO_ART + '''  <div class="wrap ar">
    <div class="avatar"><img src="img/portrait.webp" width="440" height="440" alt="محمد العبره" fetchpriority="high"></div>
    <p class="eyebrow">عمّان، الأردن &#183; متاح الآن</p>
    <h1>محمد العبره</h1>
    <p class="arname" lang="en" dir="ltr" style="text-align:right">Mohammad Alabra</p>
    <p class="role">مهندس حلول &#183; ذكاء اصطناعي وتعلّم آلة &#183; ذكاء اصطناعي وكيلي &#183; إنترنت الأشياء الذكي &#183; التحوّل الرقمي &#183; الأمن السيبراني</p>
    <p class="lede">أصمّم وأنفّذ أنظمة ذكاء اصطناعي وكيلية، ومنتجات ذكاء اصطناعي عربية أولاً، ومنصّات رؤية حاسوبية، وحلول إنترنت أشياء ذكية لمؤسسات في الأردن والخليج &#8212; وأنا المؤسس والرئيس التقني لشركة رمال للذكاء الاصطناعي وإنترنت الأشياء (RAIOTTECH).</p>
    <ul class="chips">
      <li>أكثر من 20 عاماً في تقنية المعلومات</li><li>نحو 5 سنوات في الذكاء الاصطناعي وتعلّم الآلة</li>
      <li>نحو 4 سنوات في الذكاء الاصطناعي التوليدي</li><li>نحو 15 عاماً في إدارة المشاريع وقيادة الفرق</li>
      <li>العربية والإنجليزية</li><li>عن بُعد، بتوقيت GMT+3</li>
    </ul>
    <div class="cta">
      <a class="btn btn-primary" href="ar-contact.html">ابدأ محادثة</a>
      <a class="btn btn-ghost" href="ar-work.html">اطّلع على الأعمال</a>
      <a class="btn btn-ghost" href="https://www.linkedin.com/in/mohammadalabra" rel="me noopener">LinkedIn</a>
    </div>
  </div>
</header>
''' + BAND + '''<main id="main">
<section>
  <div class="wrap ar">
    <p class="sec-tag">ما الذي أعمله</p>
    <h2>أنظمة ذكاء اصطناعي في بيئة الإنتاج، لا عروضاً توضيحية</h2>
    <p class="sec-intro">عملي يقع عند النقطة التي يتحوّل فيها نموذج لغوي أو قاعدة بيانات أو بثّ كاميرا أو شبكة مستشعرات إلى نظام تعتمد عليه المؤسسة كل يوم &#8212; بصلاحيات وصول، وقابلية تدقيق، ودعم للغة العربية، وبمسؤول يستطيع أن يشرح كيف نشأت كل إجابة.</p>
    <div class="pillars">
      <article class="pillar">
        <div class="ic" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="5" r="2.4"/><circle cx="5" cy="18" r="2.4"/><circle cx="19" cy="18" r="2.4"/><path d="M12 7.4v4.2M12 11.6 6.4 16M12 11.6 17.6 16"/></svg></div>
        <h3>الذكاء الاصطناعي الوكيلي</h3>
        <p>مسارات عمل متعدّدة الخطوات بأطر LangGraph وCrewAI تنفّذ مهامّ تشغيلية حقيقية في مكاتب الخدمة والمشتريات وتهيئة الموظفين &#8212; لا أن تكتفي بالإجابة عن الأسئلة.</p>
      </article>
      <article class="pillar">
        <div class="ic" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="5.5" rx="7.5" ry="2.8"/><path d="M4.5 5.5v6c0 1.55 3.36 2.8 7.5 2.8s7.5-1.25 7.5-2.8v-6"/><path d="M4.5 11.5v6c0 1.55 3.36 2.8 7.5 2.8s7.5-1.25 7.5-2.8v-6"/></svg></div>
        <h3>وصول الذكاء الاصطناعي إلى بيانات المؤسسة</h3>
        <p>تحويل ثنائي اللغة من العربية والإنجليزية إلى استعلامات SQL، يحوّل السؤال التجاري إلى استعلام صحيح ولوحة مؤشرات &#8212; لا إلى جملة قد تكون خاطئة.</p>
      </article>
      <article class="pillar">
        <div class="ic" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 12s3.6-6.5 9.5-6.5S21.5 12 21.5 12s-3.6 6.5-9.5 6.5S2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="2.7"/></svg></div>
        <h3>الرؤية الحاسوبية وإنترنت الأشياء الذكي</h3>
        <p>التعرّف على الوجوه، وتحليلات كاميرات المراقبة، وكشف السرقة في المتاجر، وشبكات المستشعرات، ومراقبة كفاءة الطاقة، والصيانة التنبّؤية &#8212; مع تحليل يعمل على الحافة.</p>
      </article>
      <article class="pillar">
        <div class="ic" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.8 4.5 6v6c0 4.5 3.1 7.9 7.5 9.2 4.4-1.3 7.5-4.7 7.5-9.2V6Z"/><path d="m9.2 12 2 2 3.6-3.8"/></svg></div>
        <h3>حوكمة الذكاء الاصطناعي وأمنه</h3>
        <p>الحماية من حقن التعليمات، وإخفاء البيانات الشخصية، وضبط صلاحيات الوصول، وسجلّات التدقيق &#8212; مع منصّات تقييم تختبر هل يتصرّف النظام كما حُدّد له.</p>
      </article>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap ar">
    <p class="sec-tag">باختصار</p>
    <h2>معلومات أساسية</h2>
    <dl class="glance">
      <div><dt>الاسم</dt><dd>محمد العبره &#183; <span lang="en" dir="ltr">Mohammad Alabra</span></dd></div>
      <div><dt>الدور الحالي</dt><dd>المؤسس والرئيس التقني، رمال للذكاء الاصطناعي وإنترنت الأشياء، منذ تشرين الأول (أكتوبر) 2022</dd></div>
      <div><dt>المقر</dt><dd>عمّان، الأردن &#8212; العمل عن بُعد بتوقيت GMT+3</dd></div>
      <div><dt>الأسواق</dt><dd>الأردن ودول مجلس التعاون الخليجي، مع حضور في الرياض عبر «الجراج»</dd></div>
      <div><dt>الخبرة</dt><dd>أكثر من عشرين عاماً في تقنية المعلومات، منها نحو خمس في الذكاء الاصطناعي وتعلّم الآلة</dd></div>
      <div><dt>التعليم</dt><dd>بكالوريوس نظم المعلومات الحاسوبية، جامعة اليرموك، الأردن، 2005</dd></div>
      <div><dt>اللغات</dt><dd>العربية (اللغة الأم)، الإنجليزية (إتقان مهني)</dd></div>
      <div><dt>الإتاحة</dt><dd>فوراً، للعمل بدوام كامل أو بعقود أو بشكل حر، عن بُعد أو هجين</dd></div>
      <div><dt>أتعاب العمل الحر</dt><dd>تبدأ من 50 دولاراً أمريكياً للساعة؛ وتُناقش الشروط الأخرى مباشرة</dd></div>
    </dl>
  </div>
</section>
''' + next_ar([
  ("ar-work.html","المنتجات والمنصّات","ثمانية أنظمة ذكاء اصطناعي بنيتُها في رمال."),
  ("ar-cases.html","دراسات الحالة","مشروعان: من المشكلة إلى طريقة قياس النجاح."),
  ("ar-experience.html","الخبرات والمهارات","عشرون عاماً، من الدعم الفني إلى هندسة حلول الذكاء الاصطناعي."),
  ("ar-contact.html","تواصل معي","أخبرني بما تبنيه أو بما تبحث عنه."),
]) + '</main>\n' + FOOT_AR
write("ar.html", home)


# ---------------------------------------------------------------- نبذة
about = head("ar-about.html",
  "نبذة عن محمد العبره — مهندس حلول ذكاء اصطناعي في عمّان",
  "من هو محمد العبره: أكثر من عشرين عاماً في تقنية المعلومات، المؤسس والرئيس التقني لشركة رمال، خريج جامعة اليرموك، وجوائز منها جائزة أورنج الأردن للمسؤولية المجتمعية.",
  lang="ar", rtl=True)
about += nav("ar-about.html", ar=True)
about += phead_ar("نبذة", "نبذة عن محمد العبره",
  "مهندس حلول وأنظمة ذكاء اصطناعي في عمّان، ومؤسس شركة ذكاء اصطناعي وإنترنت أشياء تخدم الأردن والخليج.")
about += '''<main id="main">
<section>
  <div class="wrap ar">
    <p class="sec-tag">الخلفية</p>
    <h2>من إدارة تقنية المعلومات إلى هندسة الذكاء الاصطناعي</h2>
    <p class="sec-intro">أبني أنظمة ذكاء اصطناعي تعمل في بيئة الإنتاج. وعملي يقع عند النقطة التي يتحوّل فيها نموذج لغوي كبير أو قاعدة بيانات أو بثّ كاميرا أو شبكة مستشعرات إلى نظام تعتمد عليه المؤسسة كل يوم — بصلاحيات وصول، وقابلية تدقيق، ودعم للغة العربية، وبمسؤول يستطيع أن يشرح كيف نشأت كل إجابة.</p>
    <p class="sec-intro">أعمل بالعربية والإنجليزية، وهذا مهمّ في السوقين الأردني والخليجي حيث يجب أن يجيب النظام عن سؤال عربي عن بيانات عربية بالكفاءة نفسها التي يجيب بها عن سؤال إنجليزي. وقبل تخصّصي في الذكاء الاصطناعي أمضيت أكثر من عقد مديراً لتقنية المعلومات ومستشاراً لأنظمة تخطيط الموارد، ولهذا أؤطّر عمل الذكاء الاصطناعي بلغة العمليات ودورات الشراء وإدارة التغيير، لا بلغة النماذج وحدها.</p>
  </div>
</section>

<section class="alt">
  <div class="wrap ar">
    <p class="sec-tag">كيف أعمل مع العملاء</p>
    <h2>أربع صيغ للتعاون</h2>
    <div class="pillars">
      <article class="pillar"><h3>هندسة الحلول</h3><p>تحديد البنية ومسار البيانات ومعايير التقييم ونموذج الأمن لبرنامج ذكاء اصطناعي أو إنترنت أشياء قبل أن يكتب أحد سطراً من الشيفرة.</p></article>
      <article class="pillar"><h3>التنفيذ العملي</h3><p>بناء النظام بلغة بايثون وإطار FastAPI، مع الاسترجاع المعزّز وأطر الوكلاء ونماذج الرؤية وقواعد البيانات.</p></article>
      <article class="pillar"><h3>القيادة التقنية</h3><p>قيادة فرق الهندسة، وإدارة علاقات المورّدين وأصحاب المصلحة، وتحمّل مسؤولية التسليم وفق خطة.</p></article>
      <article class="pillar"><h3>الاستشارات</h3><p>جاهزية المؤسسة للذكاء الاصطناعي، وسياسات الحوكمة، وخرائط طريق التحوّل الرقمي للجهات الحكومية والمؤسسات.</p></article>
    </div>
  </div>
</section>

<section>
  <div class="wrap ar">
    <p class="sec-tag">تقدير</p>
    <h2>جوائز وأعمال مبكّرة</h2>
    <div class="awards">
      <article class="award"><p class="yr">2018</p><h3>جائزة أورنج الأردن للمسؤولية المجتمعية</h3><p>عن منصّة EduAI للتعليم السلوكي المدعوم بالذكاء الاصطناعي.</p></article>
      <article class="award"><p class="yr">2017</p><h3>المركز الثاني في هاكاثون أمنية لإنترنت الأشياء</h3><p>عن غرفة حسّية مخصّصة تجمع إنترنت الأشياء والذكاء الاصطناعي لعلاج التوحّد.</p></article>
      <article class="award"><p class="yr">منذ 2008</p><h3>الواقع الافتراضي والمعزّز في تقييم سلوك التوحّد</h3><p>بدأت العمل على الواقع الافتراضي والمعزّز في تقييم سلوك التوحّد عام 2008، قبل أن تشيع هذه المقاربات في المنطقة بوقت طويل — وهي بداية خيط طويل من تطبيق التقنيات الناشئة على التعليم والاحتياجات السلوكية.</p></article>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap ar">
    <p class="sec-tag">التعليم واللغات</p>
    <h2>التأهيل</h2>
    <div class="pillars">
      <article class="pillar"><h3>التعليم</h3><p>بكالوريوس نظم المعلومات الحاسوبية، جامعة اليرموك، إربد، الأردن — من 2001 حتى التخرّج عام 2005.</p></article>
      <article class="pillar"><h3>التدريب المهني</h3><p>تنصيب وتهيئة SuSE Linux Enterprise · حلول الطباعة PRISMAproduction · البرمجة بـ Microsoft .NET على Visual Studio 2005 · القيادة وبناء الفرق والتفكير الإبداعي.</p></article>
      <article class="pillar"><h3>اللغات</h3><p>العربية لغتي الأم، والإنجليزية بإتقان مهني. أقدّم التوثيق التقني وورش العملاء وأنظمة الذكاء الاصطناعي باللغتين.</p></article>
    </div>
  </div>
</section>
''' + next_ar([
  ("ar-work.html","المنتجات والمنصّات","ثمانية أنظمة ذكاء اصطناعي."),
  ("ar-experience.html","الخبرات","عشرون عاماً، دوراً بدور."),
  ("ar-contact.html","تواصل معي","ابدأ محادثة."),
]) + '</main>\n' + FOOT_AR
write("ar-about.html", about)


# ---------------------------------------------------------------- المنتجات
def figicon(path):
    return ('<figure><svg viewBox="0 0 120 60" aria-hidden="true" focusable="false">'
            '<g transform="translate(60 30)" fill="none" stroke="#7fdcc0" stroke-width="1.6" '
            'stroke-linecap="round" stroke-linejoin="round">%s</g></svg></figure>' % path)


work = head("ar-work.html",
  "الأعمال — منتجات ومنصّات ذكاء اصطناعي بناها محمد العبره",
  "المنتجات التي صمّمها وبناها محمد العبره عبر رمال: AIBI Flow، وAI Guard، وبيان، ومنصّة رؤية حاسوبية، وأتمتة مسارات العمل الوكيلية، ومراقبة إنترنت الأشياء الذكي، وأدوات تصميم الطاقة الشمسية، ومحرّكات الامتثال الهندسي.",
  lang="ar", rtl=True)
work += nav("ar-work.html", ar=True)
work += phead_ar("المنتجات", "منتجات ومنصّات ذكاء اصطناعي",
  "هذه هي الأنظمة التي صمّمتُها وبنيتُها عبر رمال. كلّ واحد منها وُجد لأن مشكلة تشغيلية بعينها لم يكن لها حلّ جاهز في سوق ناطق بالعربية.")
work += '''<main id="main">
<section>
  <div class="wrap ar">
    <div class="cards">

      <article class="card">
        ''' + figicon('<path d="M-30-10h24a4 4 0 0 1 4 4v8a4 4 0 0 1-4 4h-18l-6 5v-5a4 4 0 0 1-4-4v-8a4 4 0 0 1 4-4Z"/><path d="M4-12h26M4-4h26M4 4h18" stroke="#19a383"/><circle cx="-18" cy="-2" r="1.4" fill="#7fdcc0" stroke="none"/>') + '''
        <div class="body">
          <h3>AIBI Flow — من اللغة الطبيعية العربية والإنجليزية إلى SQL</h3>
          <p>من لا يكتب SQL لا يستطيع أن يحصل على إجابة من بيانات مؤسسته هو نفسه، والأسئلة العربية تُربك أغلب مساعدي التحليل المبنيّة للإنجليزية أولاً. تأخذ AIBI Flow السؤال بالعربية أو الإنجليزية، وتربطه بمخطّط قاعدة البيانات الحقيقي، وتولّد استعلاماً صحيحاً، وتعيد لوحة مؤشرات أو مؤشّر أداء بدل جملة قد تكون خاطئة. وهي حتميّة أولاً، أي أن الأسئلة المتكرّرة تسلك مسارات استعلام مُتحقَّقاً منها بدل أن يعيد النموذج اختراعها في كل طلب.</p>
          <ul class="stack"><li>Python</li><li>FastAPI</li><li>LLMs</li><li>RAG</li><li>SQL</li><li>BigQuery</li><li>لوحات مؤشرات</li></ul>
        </div>
      </article>

      <article class="card">
        <figure class="shot"><img src="img/ai-guard.webp" alt="AI Guard — طبقة حوكمة للذكاء الاصطناعي التوليدي" width="1280" height="720" loading="lazy" decoding="async"></figure>
        <div class="body">
          <h3>AI Guard — أمن الذكاء الاصطناعي التوليدي وحوكمته</h3>
          <p>المؤسسة التي تضع نموذجاً لغوياً أمام بياناتها ترث سطح هجوم جديداً: حقن التعليمات، وتسرّب البيانات عبر المطالبات، وغياب أي سجلّ لمن سأل عن ماذا. وAI Guard هي الطبقة بين المستخدمين والنماذج — حماية من حقن التعليمات، وإخفاء للبيانات الشخصية، وضبط للوصول مربوط بصلاحيات المستخدم الفعلية، وسجلّات تدقيق تجعل أي نشر للذكاء الاصطناعي قابلاً لمراجعة فريق الامتثال.</p>
          <ul class="stack"><li>Python</li><li>FastAPI</li><li>بوّابات LLM</li><li>محرّكات سياسات</li><li>كشف PII</li><li>سجلّات تدقيق</li><li>SIEM/SOAR</li></ul>
        </div>
      </article>

      <article class="card">
        <figure class="shot"><img src="img/bayan-tasks.webp" alt="بيان — لوحة المهام والفريق" width="1200" height="833" loading="lazy" decoding="async"></figure>
        <div class="body">
          <h3>بيان — إدارة مشاريع ومحافظ عربية أولاً</h3>
          <p>أدوات إدارة المشاريع في المنطقة كلّها تقريباً إنجليزية أولاً، فتجد الفرق الناطقة بالعربية نفسها إمّا تعمل بلغة ثانية أو تحتفظ بالخطة الحقيقية في جداول بيانات. «بيان» منصّة عربية أولاً لإدارة المشاريع والمحافظ، مع وكلاء ذكاء اصطناعي يصوغون الخطط ويتابعون التقدّم عبر المحفظة ويُبرزون المخاطر، مبنيّة على الطريقة التي ترفع بها الفرق في الأردن والخليج تقاريرها فعلاً.</p>
          <ul class="stack"><li>Python</li><li>FastAPI</li><li>LangGraph</li><li>CrewAI</li><li>LLMs</li><li>SQL</li><li>معالجة اللغة العربية</li></ul>
        </div>
      </article>

      <article class="card">
        ''' + figicon('<rect x="-34" y="-18" width="68" height="36" rx="4" stroke="#2f8a71"/><rect x="-26" y="-10" width="18" height="22" rx="2"/><rect x="-2" y="-6" width="15" height="18" rx="2" stroke="#19a383"/><rect x="18" y="-9" width="14" height="21" rx="2" stroke="#19a383"/>') + '''
        <div class="body">
          <h3>منصّة رؤية حاسوبية — تعرّف ومكتبات مرجعية وتحليلات كاميرات</h3>
          <p>أغلب المؤسسات تملك كاميرات أصلاً ولا تحصل منها على شيء يُذكر. تغطّي هذه المنصّة التعرّف على الوجوه وتسجيلها، وإدارة المكتبات المرجعية على نطاق واسع، والتحليلات فوق شبكات الكاميرات القائمة، وسيناريوهات التجزئة مثل كشف السرقة في محلات الذهب والمجوهرات — مصمّمة لتعمل على الكاميرات التي يملكها العميل بالفعل بدل أن تفرض شبكة جديدة.</p>
          <ul class="stack"><li>Python</li><li>YOLO</li><li>TensorFlow</li><li>PyTorch</li><li>تضمينات الوجوه</li><li>Edge AI</li><li>Docker</li></ul>
        </div>
      </article>

      <article class="card">
        <figure class="shot"><img src="img/raiot-agentic.webp" alt="RAIOT Agentic — مسار عمل وكيلي" width="540" height="960" loading="lazy" decoding="async"></figure>
        <div class="body">
          <h3>أتمتة مسارات العمل بالذكاء الاصطناعي الوكيلي</h3>
          <p>العمليات الداخلية المتكرّرة تستهلك وقت الموظفين دون أن تنتج حكماً أو تقديراً. أبني مسارات عمل وكيلية لمكاتب خدمات تقنية المعلومات والمشتريات وتهيئة الموظفين الجدد، حيث ينفّذ الوكيل العملية متعدّدة الخطوات — يجمع المعلومات، ويتصرّف داخل أنظمة العمل، ويصعّد إلى إنسان عند حدّ محدّد سلفاً — بدل أن يقترح على الموظف ما ينبغي فعله فحسب.</p>
          <ul class="stack"><li>LangGraph</li><li>CrewAI</li><li>LangChain</li><li>Python</li><li>FastAPI</li><li>ERP وITSM</li></ul>
        </div>
      </article>

      <article class="card">
        ''' + figicon('<path d="M-30 16v-14h24v-14h24v14" stroke="#2f8a71"/><circle cx="-30" cy="16" r="3.5" fill="#7fdcc0" stroke="none"/><circle cx="-6" cy="2" r="3.5" fill="#7fdcc0" stroke="none"/><circle cx="18" cy="-12" r="3.5" fill="#7fdcc0" stroke="none"/><path d="M-36 8a9 9 0 0 1 12 0M-12-6a9 9 0 0 1 12 0M12-20a9 9 0 0 1 12 0" stroke="#19a383"/>') + '''
        <div class="body">
          <h3>إنترنت الأشياء الذكي والمراقبة الذكية</h3>
          <p>بيانات المستشعرات لا تنفع إلا إذا تصرّف أحد بناءً عليها. تربط هذه التطبيقات شبكات المستشعرات ومنصّات الأجهزة القادرة على الذكاء الاصطناعي بتحليلات تقود كفاءة الطاقة والصيانة التنبّؤية، مع إبقاء الاستدلال على الحافة حيث يجعل الاتصال وزمن الاستجابة الرحلة إلى السحابة غير عملية.</p>
          <ul class="stack"><li>منصّات IoT</li><li>Edge AI</li><li>Python</li><li>السلاسل الزمنية</li><li>Azure</li><li>GCP</li><li>Docker</li></ul>
        </div>
      </article>

      <article class="card">
        ''' + figicon('<g transform="skewX(-16)" stroke="#2f8a71"><rect x="-32" y="-14" width="22" height="13" rx="1"/><rect x="-7" y="-14" width="22" height="13" rx="1"/><rect x="-32" y="2" width="22" height="13" rx="1"/><rect x="-7" y="2" width="22" height="13" rx="1" stroke="#7fdcc0"/></g><circle cx="26" cy="-10" r="6" stroke="#c9a227"/><path d="M26-21v3M26-2v3M15-10h3M34-10h3" stroke="#c9a227"/>') + '''
        <div class="body">
          <h3>أدوات ذكاء اصطناعي لتصميم محطات الطاقة الشمسية الكبرى</h3>
          <p>تصميم الجانب المستمر من محطة كهروضوئية بحجم المرافق عمل بطيء وهندسي وكثير الأخطاء حين يُنجز يدوياً في برامج التصميم. تتكامل هذه الأداة مع AutoCAD لمساعدة المصمّم والتحقّق من تصميم الجانب المستمر، وتفحص المخطّط مقابل القواعد الهندسية بدل أن تترك كل فحص للمراجعة البشرية.</p>
          <ul class="stack"><li>Python</li><li>AutoCAD/DXF</li><li>الهندسة الرياضية</li><li>محرّكات قواعد</li></ul>
        </div>
      </article>

      <article class="card">
        ''' + figicon('<rect x="-34" y="-18" width="26" height="36" rx="3" stroke="#2f8a71"/><path d="M-28-10h14M-28-4h14M-28 2h9" stroke="#4d9c86"/><path d="M-4 0h8" stroke="#2f8a71" stroke-dasharray="3 3"/><rect x="8" y="-14" width="28" height="28" rx="4" stroke="#7fdcc0"/><path d="M14-5l3 3 6-7" stroke="#19a383"/><path d="M14 6l3 3 6-7" stroke="#19a383"/>') + '''
        <div class="body">
          <h3>أتمتة الامتثال الهندسي ومنصّات تقييم الذكاء الاصطناعي</h3>
          <p>مراجعة الامتثال للكودات عمل قراءة وثائق، وهو بالضبط ما ينبغي للذكاء الاصطناعي أن يساعد فيه — بشرط أن يكون موثوقاً. أبني محرّكات أتمتة امتثال تقرأ المخطّطات والوثائق الهندسية مقابل الكودات المنشورة، مقرونةً بمنصّات تقييم خصومية تحاول عمداً أن تدفع النظام إلى إجابة خاطئة، حتى يُعرف حدّ دقّته الحقيقي قبل أن يصل إلى عميل.</p>
          <ul class="stack"><li>Python</li><li>LLMs</li><li>RAG</li><li>تحليل الوثائق</li><li>منصّات تقييم</li></ul>
        </div>
      </article>

    </div>
  </div>
</section>
''' + next_ar([
  ("ar-cases.html","دراسات الحالة","كيف دخل اثنان منها بيئة عميل حقيقية."),
  ("ar-experience.html","الخبرات","من أين يأتي هذا الحكم الهندسي."),
  ("ar-contact.html","تواصل معي","أخبرني بما تبنيه."),
]) + '</main>\n' + FOOT_AR
write("ar-work.html", work)


# ---------------------------------------------------------------- دراسات الحالة
cases = head("ar-cases.html",
  "دراسات الحالة — مشاريع ذكاء اصطناعي نفّذها محمد العبره",
  "مشروعان عبر رمال: مراقبة السلامة بالفيديو الذكي فوق الكاميرات القائمة، والتكامل مع منصّة نفيس (NPHIES) مع تحقّق بالذكاء الاصطناعي لقطاع الرعاية الصحية السعودي.",
  lang="ar", rtl=True)
cases += nav("ar-cases.html", ar=True)
cases += phead_ar("دراسات الحالة", "دراسات الحالة",
  "مشاريع نُفّذت عبر رمال. لا تُذكر أسماء العملاء، والمقاييس أدناه هي المؤشّرات المتّفق عليها مع العميل قبل بدء العمل — لا نتائج تُدّعى بعده.")
cases += '''<main id="main">
<section>
  <div class="wrap ar">
    <div class="cases">
      <article class="case">
        <p class="kind">رؤية حاسوبية &#183; السلامة الصناعية</p>
        <h3>مراقبة السلامة بالفيديو الذكي</h3>
        <p class="ar-sub" lang="en" dir="ltr" style="text-align:right">Smart video safety monitoring</p>
        <h4>التحدّي</h4>
        <p>تفرض أنظمة السلامة المهنية في المواقع الصناعية ومواقع البناء ارتداء معدّات الوقاية الشخصية، لكن لا أحد يستطيع مراقبة كل كاميرا طوال الوقت — واستبدال شبكة الكاميرات القائمة بأخرى «ذكية» مكلف وبطيء.</p>
        <h4>الحل</h4>
        <p>رؤية حاسوبية تعمل فوق بثّ الكاميرات منخفضة التكلفة الموجودة أصلاً، تكشف غياب معدّات الوقاية ومخالفات الالتزام لحظة وقوعها، دون استبدال أي كاميرا.</p>
        <h4>كيف يُقاس النجاح</h4>
        <ul class="kpis"><li>دقّة كشف معدّات الوقاية</li><li>الزمن من المخالفة إلى كشفها</li><li>عدد الكاميرات المغطّاة دون استبدال</li><li>اتجاه المخالفات عبر الزمن</li></ul>
      </article>

      <article class="case">
        <p class="kind">الرعاية الصحية &#183; المملكة العربية السعودية</p>
        <h3>التكامل مع نفيس (NPHIES) مع تحقّق بالذكاء الاصطناعي</h3>
        <p class="ar-sub" lang="en" dir="ltr" style="text-align:right">NPHIES integration with AI validation</p>
        <h4>التحدّي</h4>
        <p>«نفيس» هي المنصّة الوطنية السعودية التي يتبادل عبرها مقدّمو الخدمة وشركات التأمين معاملات الأهلية والموافقات المسبقة والمطالبات وفق معيار HL7 FHIR. وأي حقل ناقص أو خاطئ يعني رفض المعاملة أو تأخّرها، أي إعادة عمل على الفريق وتحصيلاً أبطأ.</p>
        <h4>الحل</h4>
        <p>ربط مسارات الأهلية والموافقات المسبقة والمطالبات بنفيس، مع تحقّق آلي مدعوم بالذكاء الاصطناعي يلتقط المشكلات قبل الإرسال، وتقارير تمنح الفريق رؤية واضحة لحالة المعاملات.</p>
        <h4>كيف يُقاس النجاح</h4>
        <ul class="kpis"><li>نسبة المطالبات المرفوضة</li><li>زمن معالجة الموافقة المسبقة</li><li>الأخطاء الملتقطة قبل الإرسال</li></ul>
      </article>
    </div>
    <p class="note">الأعمال المنفّذة لحساب جهات عمل أخرى موصوفة تحت اسم جهة العمل تلك في <a href="ar-experience.html">صفحة الخبرات</a>، ولا تُعرض هنا.</p>
  </div>
</section>
''' + next_ar([
  ("ar-work.html","المنتجات والمنصّات","المنتجات وراء هذه المشاريع."),
  ("ar-contact.html","تحدٍّ مشابه؟","أخبرني به وسأقول لك بصراحة هل أستطيع المساعدة."),
]) + '</main>\n' + FOOT_AR
write("ar-cases.html", cases)


# ---------------------------------------------------------------- الخبرات
ROLES_AR = [
 ("تشرين الأول (أكتوبر) 2022 – الآن", "المؤسس والرئيس التقني / مدير العمليات",
  "رمال للذكاء الاصطناعي وإنترنت الأشياء (RAIOTTECH) — عمّان، الأردن",
  "أسّستُ رمال وأقودها، وهي شركة ذكاء اصطناعي وإنترنت أشياء تخدم الأردن ودول الخليج. أملك التوجّه التقني والبنية المعمارية لكل منتج تطرحه الشركة، بما فيها AIBI Flow وAI Guard وبيان ومنصّة الرؤية الحاسوبية، وأقود مشاريع العملاء من الهندسة حتى التسليم.", False),
 ("حزيران (يونيو) 2026 – كانون الأول (ديسمبر) 2026", "مستشار أول للذكاء الاصطناعي والحلول",
  "Observer Technology &amp; Solutions",
  "هندسة حلول الذكاء الاصطناعي وتنفيذها لبرامج السلامة العامة والقيادة والتحكّم في دول الخليج.", True),
 ("آب (أغسطس) 2021 – تشرين الأول (أكتوبر) 2022", "مدير تقنية المعلومات",
  "المستقبل الرقمي (Future Digital)",
  "قدتُ وظيفة تقنية المعلومات: البنية التحتية والأنظمة وتقديم الخدمة والفريق المسؤول عنها.", True),
 ("أيلول (سبتمبر) 2016 – أيلول (سبتمبر) 2021", "مستشار أنظمة تخطيط موارد المؤسسات",
  "تطوير للخدمات التعليمية (Talemia) — المملكة العربية السعودية",
  "خمس سنوات من العمل على أنظمة المؤسسات في السوق السعودي، شملت تطبيق Oracle Fusion. وهذه هي الأرضية التي تكوّنت عليها قناعتي لاحقاً بأن الذكاء الاصطناعي يجب أن يُربط بعمليات العمل الحقيقية وببيانات أنظمة تخطيط الموارد، لا أن يُركَّب بجانبها.", True),
 ("أيلول (سبتمبر) 2014 – آب (أغسطس) 2016", "مستشار تقنية معلومات مستقل", "عمل حر",
  "استشارات مستقلة في أنظمة تقنية المعلومات والبنية التحتية واختيار التقنيات لعملاء متنوّعين.", True),
 ("تشرين الثاني (نوفمبر) 2012 – آب (أغسطس) 2014", "مدير تقنية المعلومات وخبير تعليمي",
  "Kay Technology",
  "جمعتُ بين إدارة تقنية المعلومات والخبرة في تقنيات التعليم، فكنت الجسر بين التنفيذ التقني وبين كيفية استخدام تقنيات التعلّم فعلياً داخل المؤسسات.", True),
 ("تشرين الأول (أكتوبر) 2010 – تشرين الأول (أكتوبر) 2012", "مدير تقنية المعلومات", "New Thinkers",
  "أدرتُ عمليات تقنية المعلومات وأنظمتها والدعم فيها.", True),
 ("2009 – 2010", "فني مكتب مساعدة", "شركة كوكا كولا للمشروبات — الأردن",
  "دعم تقني في الخطّ الأول داخل عملية تصنيع وتوزيع كبيرة.", True),
 ("آذار (مارس) 2005 – نيسان (أبريل) 2009", "دعم فني ومحلّل أنظمة", "Network Office Supplies",
  "أول دور مهني: الدعم الفني وتحليل الأنظمة، بدأته في سنة تخرّجي.", True),
]
tl_ar = "\n".join(
 '      <li%s>\n        <span class="dot" aria-hidden="true"></span>\n'
 '        <p class="when">%s</p>\n        <h3>%s</h3>\n'
 '        <p class="org">%s</p>\n        <p class="what">%s</p>\n      </li>'
 % (' class="past"' if past else '', w, t, o, d) for (w, t, o, d, past) in ROLES_AR)

SKILLS_AR = [
 ('<circle cx="12" cy="12" r="3"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l3 3M16 16l3 3M19 5l-3 3M8 16l-3 3"/>',
  "الذكاء الاصطناعي وتعلّم الآلة والوكلاء",
  ["الذكاء الاصطناعي الوكيلي","LangGraph","CrewAI","LangChain","الاسترجاع المعزّز (RAG)","OpenAI ونماذج لغوية أخرى","هندسة المطالبات","معالجة اللغة الطبيعية","معالجة اللغة العربية","من اللغة الطبيعية إلى SQL","TensorFlow","PyTorch","منصّات تقييم الذكاء الاصطناعي"]),
 ('<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="2.6"/>',
  "الرؤية الحاسوبية والحافة",
  ["الرؤية الحاسوبية","YOLO","التعرّف على الوجوه","تحليلات كاميرات المراقبة","الذكاء الاصطناعي على الحافة","مسارات معالجة الفيديو"]),
 ('<path d="m8 17-5-5 5-5M16 7l5 5-5 5"/>',
  "الهندسة والمنصّات",
  ["Python","FastAPI","C#","SQL","BigQuery","Docker","Microsoft Azure","Google Cloud Platform","Linux","التكامل مع AutoCAD"]),
 ('<path d="M5 12h3l2-5 3 10 2-5h4"/><circle cx="12" cy="12" r="9.5"/>',
  "إنترنت الأشياء وإنترنت الأشياء الذكي",
  ["إنترنت الأشياء","بنية AIoT","شبكات المستشعرات","الصيانة التنبّؤية","مراقبة كفاءة الطاقة","منصّات المراقبة الذكية"]),
 ('<path d="M12 2.8 4.5 6v6c0 4.5 3.1 7.9 7.5 9.2 4.4-1.3 7.5-4.7 7.5-9.2V6Z"/>',
  "الأمن والحوكمة",
  ["الأمن السيبراني","حوكمة الذكاء الاصطناعي","الدفاع ضد حقن التعليمات","إخفاء البيانات الشخصية","ضبط الوصول إلى البيانات","سجلّات التدقيق","SIEM / SOAR"]),
 ('<path d="M3 20V9l6-4 6 4v11M15 20V12l6-3v11"/><path d="M2 20h20"/>',
  "أنظمة المؤسسات والقيادة",
  ["Oracle Fusion","Microsoft Dynamics AX","Odoo","التحوّل الرقمي","هندسة الحلول","إدارة المشاريع","قيادة الفرق","إدارة المورّدين"]),
]
sk_ar = "\n".join(
 '      <div class="skillset">\n        <h3><svg width="18" height="18" viewBox="0 0 24 24" fill="none" '
 'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">%s</svg> %s</h3>\n'
 '        <ul class="tags">%s</ul>\n      </div>'
 % (p, t, "".join("<li>%s</li>" % x for x in items)) for (p, t, items) in SKILLS_AR)

exp = head("ar-experience.html",
  "الخبرات والمهارات — محمد العبره",
  "مسيرة محمد العبره منذ 2005: الدعم الفني وتحليل الأنظمة، وإدارة تقنية المعلومات، واستشارات تخطيط موارد المؤسسات في السعودية، وهندسة حلول الذكاء الاصطناعي — مع الحزمة التقنية الكاملة التي يعمل بها.",
  lang="ar", rtl=True)
exp += nav("ar-experience.html", ar=True)
exp += phead_ar("الخبرات", "الخبرات والمهارات",
  "أعمل في تقنية المعلومات منذ عام 2005، وانتقلتُ من الدعم الفني وتحليل الأنظمة عبر إدارة تقنية المعلومات واستشارات تخطيط موارد المؤسسات إلى هندسة حلول الذكاء الاصطناعي وتأسيس شركة.")
exp += '''<main id="main">
<section>
  <div class="wrap ar">
    <p class="sec-tag">المسيرة</p>
    <h2>الخطّ الزمني</h2>
    <ol class="tl">
''' + tl_ar + '''
    </ol>
  </div>
</section>

<section class="alt">
  <div class="wrap ar">
    <p class="sec-tag">القدرات</p>
    <h2>المهارات التقنية والحزمة</h2>
    <div class="skillgrid">
''' + sk_ar + '''
    </div>
  </div>
</section>
''' + next_ar([
  ("ar-work.html","المنتجات والمنصّات","ما أنتجته هذه الخبرة."),
  ("ar-about.html","نبذة","التعليم والجوائز وطريقة العمل."),
  ("ar-contact.html","تواصل معي","توظّف أو تبني شيئاً؟"),
]) + '</main>\n' + FOOT_AR
write("ar-experience.html", exp)


# ---------------------------------------------------------------- التواصل
FAQ_AR_LD = {"@context":"https://schema.org","@type":"FAQPage","inLanguage":"ar","mainEntity":[
 {"@type":"Question","name":"هل محمد العبره متاح للعمل الحر أو بدوام كامل؟","acceptedAnswer":{"@type":"Answer","text":"نعم. محمد العبره متاح فوراً للعمل بدوام كامل، وبعقود محدّدة المدة، وبمشاريع عمل حر، عن بُعد من عمّان في الأردن. وتبدأ أتعاب العمل الحر من 50 دولاراً أمريكياً للساعة. وتُرسل الاستفسارات عبر نموذج التواصل في هذه الصفحة."}},
 {"@type":"Question","name":"كيف يمكن التواصل مع محمد العبره؟","acceptedAnswer":{"@type":"Answer","text":"عبر نموذج التواصل على mohammadalabra.space/ar-contact.html، أو عبر حسابه على لينكدإن linkedin.com/in/mohammadalabra وموقع شركته raiottech.com. ومقرّه عمّان في الأردن ويردّ بالعربية أو الإنجليزية."}},
 {"@type":"Question","name":"ما اللغات والمناطق التي يعمل بها محمد العبره؟","acceptedAnswer":{"@type":"Answer","text":"العربية لغته الأم والإنجليزية بإتقان مهني، ويقدّم أنظمة الذكاء الاصطناعي والتوثيق وورش العملاء باللغتين. ومقرّه عمّان في الأردن ويعمل بتوقيت GMT+3، ويخدم عملاء في الأردن ودول مجلس التعاون الخليجي بما فيها السعودية والإمارات."}},
 {"@type":"Question","name":"ما التقنيات التي يستخدمها محمد العبره؟","acceptedAnswer":{"@type":"Answer","text":"بايثون وFastAPI، مع LangGraph وCrewAI وLangChain للذكاء الاصطناعي الوكيلي، والاسترجاع المعزّز مع OpenAI ونماذج لغوية كبيرة أخرى، وSQL وBigQuery للبيانات، وTensorFlow وPyTorch وYOLO للرؤية الحاسوبية، وDocker للتحزيم، وMicrosoft Azure وGoogle Cloud Platform للنشر. وكذلك الذكاء الاصطناعي على الحافة، ومنصّات أجهزة إنترنت الأشياء، والتكامل مع AutoCAD، وأدوات SIEM وSOAR، وأنظمة تخطيط الموارد ومنها Oracle Fusion وMicrosoft Dynamics AX وOdoo."}}]}

contact = head("ar-contact.html",
  "تواصل مع محمد العبره — مهندس حلول ذكاء اصطناعي، عمّان، الأردن",
  "أرسل رسالة إلى محمد العبره بشأن مشروع ذكاء اصطناعي، أو وظيفة بدوام كامل، أو عقد، أو مشروع عمل حر. الردّ بالعربية أو الإنجليزية، عادةً خلال يوم عمل واحد.",
  extra_ld=FAQ_AR_LD, lang="ar", rtl=True)
contact += nav("ar-contact.html", ar=True)
contact += phead_ar("تواصل", "العمل معي",
  "متاح فوراً، أعمل عن بُعد من عمّان في الأردن بتوقيت GMT+3، وأخدم عملاء في الأردن ودول الخليج. وظائف بدوام كامل، وعقود محدّدة المدة، ومشاريع عمل حر، بالعربية أو الإنجليزية. يبدأ العمل الحر من 50 دولاراً أمريكياً للساعة، وتُناقش الشروط الأخرى مباشرة.")
contact += '''<main id="main">
<section>
  <div class="wrap ar">
    <div class="contact-grid">
      <div>
        <h2 style="font-size:1.35rem">أرسل رسالة</h2>
        <p style="color:var(--ink2);font-size:.95rem">أخبرني بما تبنيه أو بما توظّف من أجله. تصل الرسائل إلى بريدي مباشرة، وأردّ بالعربية أو الإنجليزية، عادةً خلال يوم عمل واحد.</p>
        <ul class="sidelist">
          <li>
            <span class="ic" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M6.94 5a2 2 0 1 1-4-.02 2 2 0 0 1 4 .02M7 8.48H3V21h4zm6.32 0H9.34V21h3.94v-6.57c0-3.66 4.77-4 4.77 0V21H22v-7.93c0-6.17-7.06-5.94-8.72-2.91z"/></svg></span>
            <div><b>لينكدإن</b><span lang="en" dir="ltr"><a href="https://www.linkedin.com/in/mohammadalabra" rel="me noopener">linkedin.com/in/mohammadalabra</a></span></div>
          </li>
          <li>
            <span class="ic" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5a16 16 0 0 1 0 19 16 16 0 0 1 0-19"/></svg></span>
            <div><b>الشركة</b><span><a href="https://raiottech.com" rel="noopener" lang="en" dir="ltr">raiottech.com</a> &#8212; رمال للذكاء الاصطناعي وإنترنت الأشياء</span></div>
          </li>
          <li>
            <span class="ic" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s7-5.6 7-11a7 7 0 1 0-14 0c0 5.4 7 11 7 11Z"/><circle cx="12" cy="10" r="2.6"/></svg></span>
            <div><b>المقر</b><span>عمّان، الأردن &#183; حضور إقليمي: «الجراج»، الرياض، السعودية</span></div>
          </li>
          <li>
            <span class="ic" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9.5"/><path d="M12 6.5V12l3.5 2"/></svg></span>
            <div><b>ساعات العمل</b><span>الأحد إلى الخميس، بتوقيت GMT+3 &#183; مرن مع توقيت الخليج وأوروبا</span></div>
          </li>
        </ul>
      </div>

      <form class="form" id="contact-form" action="https://formsubmit.co/8af20102b959b5c7ff4e8e7a6267fc53" method="POST">
        <input type="hidden" name="_subject" value="استفسار جديد من mohammadalabra.space">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_captcha" value="false">
        <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="field"><label for="f-name">الاسم</label><input id="f-name" name="name" type="text" required autocomplete="name" placeholder="الاسم الكامل"></div>
        <div class="field"><label for="f-email">البريد الإلكتروني</label><input id="f-email" name="email" type="email" required autocomplete="email" placeholder="you@company.com" dir="ltr"></div>
        <div class="field"><label for="f-org">الجهة <span style="font-weight:400;text-transform:none;letter-spacing:0">(اختياري)</span></label><input id="f-org" name="company" type="text" autocomplete="organization" placeholder="اسم المؤسسة"></div>
        <div class="field"><label for="f-type">موضوع الرسالة</label>
          <select id="f-type" name="enquiry_type">
            <option>استفسار عن مشروع أو استشارة</option><option>وظيفة بدوام كامل</option><option>وظيفة بعقد</option>
            <option>مشروع عمل حر</option><option>شراكة</option><option>شيء آخر</option>
          </select></div>
        <div class="field"><label for="f-msg">الرسالة</label><textarea id="f-msg" name="message" required placeholder="ما الذي تبنيه، وما الذي تحتاجه؟ بالعربية أو الإنجليزية."></textarea></div>
        <button class="btn btn-primary" type="submit" id="f-send">إرسال الرسالة</button>
        <p class="formnote">لا يُنشر على هذا الموقع بريد إلكتروني ولا رقم هاتف &#8212; هذا النموذج هو طريق الوصول إليّ.</p>
        <p class="status" id="f-status" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap ar">
    <p class="sec-tag">أسئلة شائعة</p>
    <h2>الأسئلة الأكثر تكراراً</h2>
    <div class="faq">
      <details open><summary>هل أنت متاح للعمل الحر أو بدوام كامل؟</summary><div class="ans">نعم &#8212; فوراً، للعمل بدوام كامل، وبعقود محدّدة المدة، وبمشاريع عمل حر، عن بُعد من عمّان في الأردن. وتبدأ أتعاب العمل الحر من 50 دولاراً أمريكياً للساعة.</div></details>
      <details><summary>ما المناطق واللغات التي تعمل بها؟</summary><div class="ans">العربية لغتي الأم والإنجليزية بإتقان مهني؛ أقدّم الأنظمة والتوثيق وورش العمل باللغتين. ومقرّي عمّان وأعمل بتوقيت GMT+3، وأخدم عملاء في الأردن ودول الخليج بما فيها السعودية والإمارات.</div></details>
      <details><summary>ماذا تعمل شركة رمال؟</summary><div class="ans">رمال للذكاء الاصطناعي وإنترنت الأشياء (RAIOTTECH) شركة ذكاء اصطناعي وإنترنت أشياء أسّستُها في تشرين الأول (أكتوبر) 2022، ومقرّها عمّان مع حضور إقليمي عبر الاحتضان في «الجراج» بالرياض. تبني أنظمة ذكاء اصطناعي وكيلية، ومنتجات ذكاء اصطناعي عربية أولاً، وأدوات حوكمة للذكاء الاصطناعي التوليدي، ومنصّات رؤية حاسوبية، وحلول مراقبة بإنترنت الأشياء الذكي.</div></details>
      <details><summary>ما التقنيات التي تستخدمها؟</summary><div class="ans">بايثون وFastAPI؛ وLangGraph وCrewAI وLangChain للذكاء الاصطناعي الوكيلي؛ والاسترجاع المعزّز مع OpenAI ونماذج لغوية أخرى؛ وSQL وBigQuery؛ وTensorFlow وPyTorch وYOLO للرؤية؛ وDocker؛ وAzure وGoogle Cloud. وكذلك الذكاء الاصطناعي على الحافة، ومنصّات إنترنت الأشياء، والتكامل مع AutoCAD، وأدوات SIEM وSOAR، وأنظمة تخطيط الموارد ومنها Oracle Fusion وDynamics AX وOdoo.</div></details>
      <details><summary>لماذا لا يوجد بريد إلكتروني ولا رقم هاتف على الموقع؟</summary><div class="ans">لإبعادهما عن برامج جمع العناوين والرسائل المزعجة. النموذج يصل إلى البريد نفسه، وأردّ منه.</div></details>
    </div>
  </div>
</section>
''' + '</main>\n' + FOOT_AR
write("ar-contact.html", contact)
