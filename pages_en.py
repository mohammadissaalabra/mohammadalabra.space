# -*- coding: utf-8 -*-
"""The English pages of mohammadalabra.space. Imported by generate.py."""
import os, json
from shell import *

# ---------------------------------------------------------------- HOME
home = head("index.html",
  "Mohammad Alabra — AI Solutions Architect &amp; Founder, RAIOTTECH (Amman, Jordan)",
  "Mohammad Alabra is a solutions architect and AI systems engineer in Amman, Jordan, and Founder &amp; CTO of RAIOTTECH. Agentic AI, Arabic natural-language-to-SQL, computer vision and AIoT for Jordan and the GCC.")
home += nav("index.html")
home += '<header class="hero">\n' + HERO_ART + '''  <div class="wrap">
    <div class="avatar"><img src="img/portrait.webp" width="440" height="440" alt="Mohammad Alabra" fetchpriority="high"></div>
    <p class="eyebrow">Amman, Jordan &#183; Available now</p>
    <h1>Mohammad Alabra</h1>
    <p class="arname" lang="ar" dir="rtl">محمد العبره</p>
    <p class="role">Solutions Architect &#183; AI &amp; Machine Learning &#183; Agentic AI &#183; AIoT &#183; Digital Transformation &#183; Cybersecurity</p>
    <p class="lede">I design and deliver agentic AI systems, Arabic-first AI products, computer vision platforms and AIoT solutions for organisations in Jordan and the Gulf &#8212; and I am the Founder &amp; CTO of RAIOTTECH (Remal AI &amp; IoT).</p>
    <ul class="chips">
      <li>20+ years in IT</li><li>~5 years AI &amp; machine learning</li><li>~4 years generative AI</li>
      <li>~15 years project &amp; team leadership</li><li>Arabic &amp; English</li><li>Remote, GMT+3</li>
    </ul>
    <div class="cta">
      <a class="btn btn-primary" href="contact.html">Start a conversation</a>
      <a class="btn btn-ghost" href="work.html">See the work</a>
      <a class="btn btn-ghost" href="https://www.linkedin.com/in/mohammadalabra" rel="me noopener">LinkedIn</a>
    </div>
  </div>
</header>
''' + BAND + '''<main id="main">
<section>
  <div class="wrap">
    <p class="sec-tag">What I do</p>
    <h2>Production AI systems, not demonstrations</h2>
    <p class="sec-intro">My work sits at the point where a language model, a database, a camera feed or a sensor network has to become something an organisation can rely on every day &#8212; with access controls, auditability, Arabic-language support and an owner who can explain how every answer was produced.</p>
    <div class="pillars">
      <article class="pillar">
        <div class="ic" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="5" r="2.4"/><circle cx="5" cy="18" r="2.4"/><circle cx="19" cy="18" r="2.4"/><path d="M12 7.4v4.2M12 11.6 6.4 16M12 11.6 17.6 16"/></svg></div>
        <h3>Agentic AI</h3>
        <p>Multi-step workflows in LangGraph and CrewAI that carry out real operational tasks in service desks, procurement and HR onboarding &#8212; not just answer questions.</p>
      </article>
      <article class="pillar">
        <div class="ic" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><ellipse cx="12" cy="5.5" rx="7.5" ry="2.8"/><path d="M4.5 5.5v6c0 1.55 3.36 2.8 7.5 2.8s7.5-1.25 7.5-2.8v-6"/><path d="M4.5 11.5v6c0 1.55 3.36 2.8 7.5 2.8s7.5-1.25 7.5-2.8v-6"/></svg></div>
        <h3>AI access to enterprise data</h3>
        <p>Bilingual Arabic and English natural-language-to-SQL that turns a business question into a correct query, a dashboard and a KPI &#8212; not a sentence that may be wrong.</p>
      </article>
      <article class="pillar">
        <div class="ic" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 12s3.6-6.5 9.5-6.5S21.5 12 21.5 12s-3.6 6.5-9.5 6.5S2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="2.7"/></svg></div>
        <h3>Computer vision &amp; AIoT</h3>
        <p>Face recognition, CCTV analytics, retail theft detection, sensor networks, energy-efficiency monitoring and predictive maintenance running at the edge.</p>
      </article>
      <article class="pillar">
        <div class="ic" aria-hidden="true"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2.8 4.5 6v6c0 4.5 3.1 7.9 7.5 9.2 4.4-1.3 7.5-4.7 7.5-9.2V6Z"/><path d="m9.2 12 2 2 3.6-3.8"/></svg></div>
        <h3>AI governance &amp; security</h3>
        <p>Prompt-injection protection, PII masking, data-access control and audit trails, with evaluation harnesses that test whether a system behaves as specified.</p>
      </article>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <p class="sec-tag">At a glance</p>
    <h2>Key facts</h2>
    <dl class="glance">
      <div><dt>Full name</dt><dd>Mohammad Alabra &#183; <span lang="ar" dir="rtl">محمد العبره</span></dd></div>
      <div><dt>Current role</dt><dd>Founder &amp; CTO, RAIOTTECH (Remal AI &amp; IoT), since October 2022</dd></div>
      <div><dt>Location</dt><dd>Amman, Jordan. Works remotely across the GMT+3 time zone.</dd></div>
      <div><dt>Markets served</dt><dd>Jordan and the GCC, with RAIOTTECH incubated at The Garage in Riyadh</dd></div>
      <div><dt>Experience</dt><dd>20+ years in IT, about 5 in AI and machine learning, about 4 in generative AI</dd></div>
      <div><dt>Education</dt><dd>BSc Computer Information Systems, Yarmouk University, Jordan, 2005</dd></div>
      <div><dt>Languages</dt><dd>Arabic (native), English (professional working proficiency)</dd></div>
      <div><dt>Availability</dt><dd>Immediately, for full-time, contract and freelance work, remote or hybrid</dd></div>
      <div><dt>Freelance rate</dt><dd>From 50 US dollars per hour; other terms discussed directly</dd></div>
    </dl>
  </div>
</section>
''' + nextstrip([
  ("work.html","The work","Eight AI products and platforms built at RAIOTTECH."),
  ("cases.html","Case studies","Two engagements, from the problem to how success is measured."),
  ("experience.html","Experience","Twenty years, from help desk to AI solution architecture."),
  ("contact.html","Get in touch","Tell me what you are building or hiring for."),
]) + '</main>\n' + FOOT
write("index.html", home)

def figicon(path, extra=""):
    return ('<figure><svg viewBox="0 0 120 60" aria-hidden="true" focusable="false">'
            '<g transform="translate(60 30)" fill="none" stroke="#7fdcc0" stroke-width="1.6" '
            'stroke-linecap="round" stroke-linejoin="round">%s</g>%s</svg></figure>' % (path, extra))

# ---------------------------------------------------------------- WORK
work = head("work.html",
  "Work — AI products and platforms built by Mohammad Alabra",
  "The AI products Mohammad Alabra has designed and built through RAIOTTECH: AIBI Flow, AI Guard, Bayan, a computer-vision platform, agentic workflow automation, AIoT monitoring, solar PV tooling and compliance engines.")
work += nav("work.html")
work += phead("Work", "AI products and platforms", "These are the systems I have designed and built through RAIOTTECH. Each one exists because a specific operational problem could not be solved with off-the-shelf software in an Arabic-speaking market.")
work += '''<main id="main">
<section>
  <div class="wrap">
    <div class="cards">

      <article class="card">
        ''' + figicon('<path d="M-30-10h24a4 4 0 0 1 4 4v8a4 4 0 0 1-4 4h-18l-6 5v-5a4 4 0 0 1-4-4v-8a4 4 0 0 1 4-4Z"/><path d="M4-12h26M4-4h26M4 4h18" stroke="#19a383"/><circle cx="-18" cy="-2" r="1.4" fill="#7fdcc0" stroke="none"/>') + '''
        <div class="body">
          <h3>AIBI Flow — Arabic and English natural language to SQL</h3>
          <p>Business users who cannot write SQL cannot get answers from their own data, and Arabic questions break most English-first analytics assistants. AIBI Flow takes a question in Arabic or English, resolves it against the real database schema, generates a correct query and returns a dashboard or KPI rather than a sentence that may be wrong. It is deterministic-first, so recurring business questions follow verified query paths instead of being re-invented by the model on every request.</p>
          <ul class="stack"><li>Python</li><li>FastAPI</li><li>LLMs</li><li>RAG</li><li>SQL</li><li>BigQuery</li><li>BI dashboards</li></ul>
        </div>
      </article>

      <article class="card">
        <figure class="shot"><img src="img/ai-guard.webp" alt="AI Guard — governance layer for generative AI" width="1280" height="720" loading="lazy" decoding="async"></figure>
        <div class="body">
          <h3>AI Guard — security and governance for generative AI</h3>
          <p>An organisation that puts a language model in front of its own data inherits a new attack surface: prompt injection, data leakage through prompts, and no record of who asked what. AI Guard is the layer between users and models — prompt-injection protection, PII masking, data-access controls tied to the user's real permissions, and audit trails that make an AI deployment reviewable by a compliance team.</p>
          <ul class="stack"><li>Python</li><li>FastAPI</li><li>LLM gateways</li><li>Policy engines</li><li>PII detection</li><li>Audit logging</li><li>SIEM/SOAR</li></ul>
        </div>
      </article>

      <article class="card">
        <figure class="shot"><img src="img/bayan-tasks.webp" alt="Bayan — tasks and team board" width="1200" height="833" loading="lazy" decoding="async"></figure>
        <div class="body">
          <h3>Bayan (بيان) — Arabic-first project and portfolio management</h3>
          <p>Project-management tools in the region are almost all English-first, so Arabic-speaking teams either work in a second language or keep the real plan in spreadsheets. Bayan is an Arabic-first project and portfolio platform with AI agents that draft plans, track progress across a portfolio and surface risks, built for how teams in Jordan and the Gulf actually report.</p>
          <ul class="stack"><li>Python</li><li>FastAPI</li><li>LangGraph</li><li>CrewAI</li><li>LLMs</li><li>SQL</li><li>Arabic NLP</li></ul>
        </div>
      </article>

      <article class="card">
        ''' + figicon('<rect x="-34" y="-18" width="68" height="36" rx="4" stroke="#2f8a71"/><rect x="-26" y="-10" width="18" height="22" rx="2"/><rect x="-2" y="-6" width="15" height="18" rx="2" stroke="#19a383"/><rect x="18" y="-9" width="14" height="21" rx="2" stroke="#19a383"/>') + '''
        <div class="body">
          <h3>Computer vision platform — recognition, galleries and CCTV analytics</h3>
          <p>Most organisations already have cameras and get almost nothing from them. This platform covers face recognition and enrolment, gallery management at scale, analytics over existing CCTV estates, and retail scenarios such as theft detection in jewellery and gold shops — designed to run on the cameras a client already owns rather than requiring a new estate.</p>
          <ul class="stack"><li>Python</li><li>YOLO</li><li>TensorFlow</li><li>PyTorch</li><li>Face embeddings</li><li>Edge AI</li><li>Docker</li></ul>
        </div>
      </article>

      <article class="card">
        <figure class="shot"><img src="img/raiot-agentic.webp" alt="RAIOT Agentic — agent workflow" width="540" height="960" loading="lazy" decoding="async"></figure>
        <div class="body">
          <h3>Agentic AI workflow automation</h3>
          <p>Repetitive internal processes consume staff time without producing judgement. I build agentic workflows for IT service desks, procurement and HR onboarding, where an agent executes the multi-step process — gathering information, acting in the business systems and escalating to a human at a defined boundary — instead of merely suggesting what a person should do next.</p>
          <ul class="stack"><li>LangGraph</li><li>CrewAI</li><li>LangChain</li><li>Python</li><li>FastAPI</li><li>ERP &amp; ITSM</li></ul>
        </div>
      </article>

      <article class="card">
        ''' + figicon('<path d="M-30 16v-14h24v-14h24v14" stroke="#2f8a71"/><circle cx="-30" cy="16" r="3.5" fill="#7fdcc0" stroke="none"/><circle cx="-6" cy="2" r="3.5" fill="#7fdcc0" stroke="none"/><circle cx="18" cy="-12" r="3.5" fill="#7fdcc0" stroke="none"/><path d="M-36 8a9 9 0 0 1 12 0M-12-6a9 9 0 0 1 12 0M12-20a9 9 0 0 1 12 0" stroke="#19a383"/>') + '''
        <div class="body">
          <h3>AIoT and smart monitoring</h3>
          <p>Sensor data is only useful if something acts on it. These deployments connect sensor networks and AI-capable device platforms to analytics that drive energy efficiency and predictive maintenance, keeping inference at the edge where connectivity and latency make cloud round-trips impractical.</p>
          <ul class="stack"><li>IoT platforms</li><li>Edge AI</li><li>Python</li><li>Time-series</li><li>Azure</li><li>GCP</li><li>Docker</li></ul>
        </div>
      </article>

      <article class="card">
        ''' + figicon('<g transform="skewX(-16)" stroke="#2f8a71"><rect x="-32" y="-14" width="22" height="13" rx="1"/><rect x="-7" y="-14" width="22" height="13" rx="1"/><rect x="-32" y="2" width="22" height="13" rx="1"/><rect x="-7" y="2" width="22" height="13" rx="1" stroke="#7fdcc0"/></g><circle cx="26" cy="-10" r="6" stroke="#c9a227"/><path d="M26-21v3M26-2v3M15-10h3M34-10h3" stroke="#c9a227"/>') + '''
        <div class="body">
          <h3>AI tooling for utility-scale solar PV design</h3>
          <p>Designing the DC side of a utility-scale photovoltaic plant is slow, geometric and error-prone when done by hand in CAD. This tool integrates with AutoCAD to assist and validate utility-scale PV DC design, checking a layout against the engineering rules instead of leaving every check to review.</p>
          <ul class="stack"><li>Python</li><li>AutoCAD/DXF</li><li>Geometry</li><li>Rules engines</li></ul>
        </div>
      </article>

      <article class="card">
        ''' + figicon('<rect x="-34" y="-18" width="26" height="36" rx="3" stroke="#2f8a71"/><path d="M-28-10h14M-28-4h14M-28 2h9" stroke="#4d9c86"/><path d="M-4 0h8" stroke="#2f8a71" stroke-dasharray="3 3"/><rect x="8" y="-14" width="28" height="28" rx="4" stroke="#7fdcc0"/><path d="M14-5l3 3 6-7" stroke="#19a383"/><path d="M14 6l3 3 6-7" stroke="#19a383"/>') + '''
        <div class="body">
          <h3>Engineering compliance automation and AI evaluation harnesses</h3>
          <p>Code-compliance review is a document-reading task that AI should help with — but only if it can be trusted. I build compliance-automation engines that read engineering drawings and documents against published codes, paired with adversarial evaluation harnesses that deliberately try to make the system give a wrong answer, so its real accuracy boundary is known before it reaches a client.</p>
          <ul class="stack"><li>Python</li><li>LLMs</li><li>RAG</li><li>Document parsing</li><li>Eval harnesses</li></ul>
        </div>
      </article>

    </div>
  </div>
</section>
''' + nextstrip([
  ("cases.html","Case studies","How two of these went into a real client environment."),
  ("experience.html","Experience","Where the engineering judgement comes from."),
  ("contact.html","Get in touch","Tell me what you are building."),
]) + '</main>\n' + FOOT
write("work.html", work)

# ---------------------------------------------------------------- ABOUT
about = head("about.html",
  "About Mohammad Alabra — AI solutions architect in Amman, Jordan",
  "Who Mohammad Alabra is: 20+ years in IT, Founder &amp; CTO of RAIOTTECH, education at Yarmouk University, awards including the Orange Jordan CSR Award, and how he engages with clients.")
about += nav("about.html")
about += phead("About", "About Mohammad Alabra", "A solutions architect and AI systems engineer in Amman, Jordan — and the founder of an AI and IoT company serving Jordan and the Gulf.")
about += '''<main id="main">
<section>
  <div class="wrap">
    <p class="sec-tag">Background</p>
    <h2>From IT management to AI architecture</h2>
    <p class="sec-intro">I build production AI systems. My work sits at the point where a large language model, a database, a camera feed or a sensor network has to become something an organisation can rely on every day — with access controls, auditability, Arabic-language support and an owner who can explain how every answer was produced.</p>
    <p class="sec-intro">I work in Arabic and English, which matters in the Jordanian and Gulf markets where an AI system has to answer an Arabic question about Arabic data as well as it answers an English one. Before specialising in AI I spent more than a decade as an IT manager and ERP consultant, which is why my AI work is framed in terms of operations, procurement cycles and change management rather than models alone.</p>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <p class="sec-tag">How I engage</p>
    <h2>Four ways I usually come in</h2>
    <div class="pillars">
      <article class="pillar"><h3>Solution architecture</h3><p>Defining the architecture, data flow, evaluation criteria and security model for an AI or AIoT programme before anyone writes code.</p></article>
      <article class="pillar"><h3>Hands-on delivery</h3><p>Building the system in Python and FastAPI with RAG, agent frameworks, vision models and SQL back ends.</p></article>
      <article class="pillar"><h3>Technical leadership</h3><p>Leading engineering teams, running vendor and stakeholder relationships, and owning delivery against a plan.</p></article>
      <article class="pillar"><h3>Advisory</h3><p>AI readiness, governance policy and digital-transformation roadmaps for public-sector and enterprise clients.</p></article>
    </div>
  </div>
</section>

<section>
  <div class="wrap">
    <p class="sec-tag">Recognition</p>
    <h2>Awards and early work</h2>
    <div class="awards">
      <article class="award"><p class="yr">2018</p><h3>Orange Jordan CSR Award</h3><p>Awarded for EduAI, an AI-powered behavioural education platform.</p></article>
      <article class="award"><p class="yr">2017</p><h3>Umniah IoT Hackathon — second place</h3><p>For an IoT and AI personalised sensory room designed for autism therapy.</p></article>
      <article class="award"><p class="yr">From 2008</p><h3>Early VR/AR in autism behaviour assessment</h3><p>I began working on virtual and augmented reality for autism behaviour assessment in 2008, well before such approaches were common in the region — the start of a long thread of applying emerging technology to education and behavioural needs.</p></article>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <p class="sec-tag">Education and languages</p>
    <h2>Training</h2>
    <div class="pillars">
      <article class="pillar"><h3>Education</h3><p>Bachelor of Science in Computer Information Systems, Yarmouk University, Irbid, Jordan — studied from 2001, completed in 2005.</p></article>
      <article class="pillar"><h3>Professional training</h3><p>SuSE Linux Enterprise installation and configuration · PRISMAproduction printing solutions · Programming Microsoft .NET with Visual Studio 2005 · Leadership, Team Building &amp; Creative Thinking.</p></article>
      <article class="pillar"><h3>Languages</h3><p>Arabic is my native language and English is at professional working proficiency. I deliver technical documentation, client workshops and AI systems in both.</p></article>
    </div>
  </div>
</section>
''' + nextstrip([
  ("work.html","The work","Eight AI products and platforms."),
  ("experience.html","Experience","Twenty years, role by role."),
  ("contact.html","Get in touch","Start a conversation."),
]) + '</main>\n' + FOOT
write("about.html", about)

# ---------------------------------------------------------------- CASES
cases = head("cases.html",
  "Case studies — AI engagements delivered by Mohammad Alabra",
  "Two RAIOTTECH engagements: AI video safety monitoring over existing cameras, and NPHIES integration with AI validation for the Saudi healthcare sector.")
cases += nav("cases.html")
cases += phead("Case studies", "Case studies", "Engagements delivered through RAIOTTECH. Clients are not named, and the measures below are the indicators agreed with the client before the work starts — not outcomes claimed after the fact.")
cases += '''<main id="main">
<section>
  <div class="wrap">
    <div class="cases">
      <article class="case">
        <p class="kind">Computer vision · industrial safety</p>
        <h3>Smart video safety monitoring</h3>
        <p class="ar-sub" lang="ar" dir="rtl">مراقبة السلامة بالفيديو الذكي</p>
        <h4>The challenge</h4>
        <p>Occupational safety rules on industrial and construction sites require personal protective equipment, but no one can watch every camera all the time — and replacing an existing estate with "smart" cameras is expensive and slow.</p>
        <h4>The solution</h4>
        <p>Computer vision running over the existing low-cost camera feeds, detecting missing protective equipment and compliance breaches as they happen, with no camera replacement.</p>
        <h4>How success is measured</h4>
        <ul class="kpis"><li>Detection accuracy for protective equipment</li><li>Time from breach to detection</li><li>Cameras covered without replacement</li><li>Breach trend over time</li></ul>
      </article>

      <article class="case">
        <p class="kind">Healthcare · Saudi Arabia</p>
        <h3>NPHIES integration with AI validation</h3>
        <p class="ar-sub" lang="ar" dir="rtl">تكامل NPHIES والتحقّق بالذكاء الاصطناعي</p>
        <h4>The challenge</h4>
        <p>NPHIES is the Saudi national platform through which providers and insurers exchange eligibility, pre-authorisation and claims transactions under HL7 FHIR. A missing or wrong field gets a transaction rejected or delayed, which means rework for the team and slower collection.</p>
        <h4>The solution</h4>
        <p>Eligibility, pre-authorisation and claims flows integrated with NPHIES, with automated AI-assisted validation that catches problems before submission, and reporting that gives the team a clear view of transaction status.</p>
        <h4>How success is measured</h4>
        <ul class="kpis"><li>Share of rejected claims</li><li>Pre-authorisation processing time</li><li>Errors caught before submission</li></ul>
      </article>
    </div>
    <p class="note">Work carried out for other employers is described under that employer on the <a href="experience.html">experience page</a>, and is not presented here.</p>
  </div>
</section>
''' + nextstrip([
  ("work.html","The work","The products behind these engagements."),
  ("contact.html","Similar challenge?","Tell me about it and I will tell you honestly whether I can help."),
]) + '</main>\n' + FOOT
write("cases.html", cases)

# ---------------------------------------------------------------- EXPERIENCE
ROLES = [
 ("October 2022 – present","Founder &amp; CTO / Director of Operations","RAIOTTECH (Remal AI &amp; IoT) — Amman, Jordan",
  "Founded and lead RAIOTTECH, an AI and IoT company serving Jordan and the GCC. I own the technical direction and architecture of every product the company ships, including AIBI Flow, AI Guard, Bayan and the computer-vision platform, and lead client engagements from architecture through delivery.", False),
 ("June 2026 – December 2026","Senior AI &amp; Solutions Consultant","Observer Technology &amp; Solutions",
  "AI solution architecture and delivery for public-safety and command-and-control programmes in the GCC.", True),
 ("August 2021 – October 2022","IT Manager","Future Digital (المستقبل الرقمي)",
  "Led the IT function: infrastructure, systems, service delivery and the team responsible for them.", True),
 ("September 2016 – September 2021","ERP Consultant","Talemia (تطوير للخدمات التعليمية) — Saudi Arabia",
  "Five years of enterprise systems work in the Saudi market, including Oracle Fusion implementation. This is the grounding for my later view that AI has to be wired into real business processes and ERP data rather than bolted on beside them.", True),
 ("September 2014 – August 2016","Freelance IT Consultant","Independent",
  "Independent consulting on IT systems, infrastructure and technology selection for a range of clients.", True),
 ("November 2012 – August 2014","IT Manager &amp; Education Expert","Kay Technology",
  "Combined IT management with education-technology expertise, bridging technical delivery and how learning technology is actually used in institutions.", True),
 ("October 2010 – October 2012","IT Manager","New Thinkers",
  "Ran the organisation's IT operations, systems and support.", True),
 ("2009 – 2010","Help Desk Technician","Coca-Cola Bottling Company of Jordan",
  "Front-line IT support in a large manufacturing and distribution operation.", True),
 ("March 2005 – April 2009","Technical Support &amp; System Analyst","Network Office Supplies",
  "First professional role: technical support and systems analysis, begun in the year I graduated.", True),
]
tl = "\n".join(
 '      <li%s>\n        <span class="dot" aria-hidden="true"></span>\n'
 '        <p class="when">%s</p>\n        <h3>%s</h3>\n'
 '        <p class="org">%s</p>\n        <p class="what">%s</p>\n      </li>'
 % (' class="past"' if past else '', w, t, o, d) for (w, t, o, d, past) in ROLES)

SKILLS = [
 ('<circle cx="12" cy="12" r="3"/><path d="M12 2v4M12 18v4M2 12h4M18 12h4M5 5l3 3M16 16l3 3M19 5l-3 3M8 16l-3 3"/>',
  "AI, machine learning and agents",
  ["Agentic AI","LangGraph","CrewAI","LangChain","RAG","OpenAI &amp; other LLMs","Prompt engineering","NLP","Arabic NLP","NL to SQL","TensorFlow","PyTorch","AI evaluation harnesses"]),
 ('<path d="M2.5 12S6 5.5 12 5.5 21.5 12 21.5 12 18 18.5 12 18.5 2.5 12 2.5 12Z"/><circle cx="12" cy="12" r="2.6"/>',
  "Computer vision and edge",
  ["Computer vision","YOLO","Face recognition","CCTV video analytics","Edge AI","Video pipelines"]),
 ('<path d="m8 17-5-5 5-5M16 7l5 5-5 5"/>',
  "Engineering and platforms",
  ["Python","FastAPI","C#","SQL","BigQuery","Docker","Microsoft Azure","Google Cloud Platform","Linux","AutoCAD integration"]),
 ('<path d="M5 12h3l2-5 3 10 2-5h4"/><circle cx="12" cy="12" r="9.5"/>',
  "IoT and AIoT",
  ["Internet of Things","AIoT architecture","Sensor networks","Predictive maintenance","Energy efficiency monitoring","Smart monitoring platforms"]),
 ('<path d="M12 2.8 4.5 6v6c0 4.5 3.1 7.9 7.5 9.2 4.4-1.3 7.5-4.7 7.5-9.2V6Z"/>',
  "Security and governance",
  ["Cybersecurity","AI governance","Prompt-injection defence","PII masking","Data-access control","Audit trails","SIEM / SOAR"]),
 ('<path d="M3 20V9l6-4 6 4v11M15 20V12l6-3v11"/><path d="M2 20h20"/>',
  "Enterprise systems and leadership",
  ["Oracle Fusion","Microsoft Dynamics AX","Odoo","Digital transformation","Solution architecture","Project management","Team leadership","Vendor management"]),
]
sk = "\n".join(
 '      <div class="skillset">\n        <h3><svg width="18" height="18" viewBox="0 0 24 24" fill="none" '
 'stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">%s</svg> %s</h3>\n'
 '        <ul class="tags">%s</ul>\n      </div>'
 % (p, t, "".join("<li>%s</li>" % x for x in items)) for (p, t, items) in SKILLS)

exp = head("experience.html",
  "Experience and skills — Mohammad Alabra",
  "Mohammad Alabra's career since 2005: technical support and systems analysis, IT management, ERP consulting in Saudi Arabia, and AI solution architecture — with the full technical stack he works in.")
exp += nav("experience.html")
exp += phead("Experience", "Experience and skills", "I have worked in information technology since 2005, moving from technical support and systems analysis through IT management and ERP consulting into AI solution architecture and company founding.")
exp += '''<main id="main">
<section>
  <div class="wrap">
    <p class="sec-tag">Career</p>
    <h2>Timeline</h2>
    <ol class="tl">
''' + tl + '''
    </ol>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <p class="sec-tag">Capabilities</p>
    <h2>Technical skills and stack</h2>
    <div class="skillgrid">
''' + sk + '''
    </div>
  </div>
</section>
''' + nextstrip([
  ("work.html","The work","What this experience has produced."),
  ("about.html","About","Education, awards and how I engage."),
  ("contact.html","Get in touch","Hiring or building something?"),
]) + '</main>\n' + FOOT
write("experience.html", exp)

# ---------------------------------------------------------------- CONTACT
FAQ_LD = {"@context":"https://schema.org","@type":"FAQPage","inLanguage":"en","mainEntity":[
 {"@type":"Question","name":"Is Mohammad Alabra available for freelance or full-time work?","acceptedAnswer":{"@type":"Answer","text":"Yes. Mohammad Alabra is available immediately for full-time employment, fixed-term contracts and freelance engagements, working remotely from Amman, Jordan. Freelance engagements start at 50 US dollars per hour. Enquiries are made through the contact form on this page."}},
 {"@type":"Question","name":"How do you contact Mohammad Alabra?","acceptedAnswer":{"@type":"Answer","text":"Through the contact form at mohammadalabra.space/contact.html, or through his LinkedIn profile at linkedin.com/in/mohammadalabra and his company website raiottech.com. He is based in Amman, Jordan and replies in Arabic or English."}},
 {"@type":"Question","name":"What languages and regions does Mohammad Alabra work in?","acceptedAnswer":{"@type":"Answer","text":"Mohammad Alabra is a native Arabic speaker with professional working proficiency in English, and he delivers AI systems, documentation and client workshops in both languages. He is based in Amman, Jordan and works across the GMT+3 time zone, serving clients in Jordan and the GCC countries including Saudi Arabia and the United Arab Emirates."}},
 {"@type":"Question","name":"What technologies does Mohammad Alabra use?","acceptedAnswer":{"@type":"Answer","text":"Python and FastAPI, with LangGraph, CrewAI and LangChain for agentic AI, retrieval-augmented generation with OpenAI and other large language models, SQL and BigQuery for data, TensorFlow, PyTorch and YOLO for computer vision, Docker for packaging, and Microsoft Azure and Google Cloud Platform for deployment. Also edge AI, IoT device platforms, AutoCAD integration, SIEM and SOAR tooling, and ERP systems including Oracle Fusion, Microsoft Dynamics AX and Odoo."}}]}

contact = head("contact.html",
  "Contact Mohammad Alabra — AI solutions architect, Amman, Jordan",
  "Send a message to Mohammad Alabra about an AI project, a full-time role, a contract or a freelance engagement. Replies in Arabic or English, usually within one working day.",
  extra_ld=FAQ_LD)
contact += nav("contact.html")
contact += phead("Contact", "Working with me", "Available immediately, working remotely from Amman, Jordan in the GMT+3 time zone, serving clients across Jordan and the GCC. Full-time roles, fixed-term contracts and freelance engagements, in Arabic or English. Freelance work starts at 50 US dollars per hour; other terms are discussed directly.")
contact += '''<main id="main">
<section>
  <div class="wrap">
    <div class="contact-grid">
      <div>
        <h2 style="font-size:1.35rem">Send a message</h2>
        <p style="color:var(--ink2);font-size:.95rem">Tell me what you are building or hiring for. Messages go straight to my inbox and I reply in Arabic or English, usually within one working day.</p>
        <ul class="sidelist">
          <li>
            <span class="ic" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><path d="M6.94 5a2 2 0 1 1-4-.02 2 2 0 0 1 4 .02M7 8.48H3V21h4zm6.32 0H9.34V21h3.94v-6.57c0-3.66 4.77-4 4.77 0V21H22v-7.93c0-6.17-7.06-5.94-8.72-2.91z"/></svg></span>
            <div><b>LinkedIn</b><span><a href="https://www.linkedin.com/in/mohammadalabra" rel="me noopener">linkedin.com/in/mohammadalabra</a></span></div>
          </li>
          <li>
            <span class="ic" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9.5"/><path d="M2.5 12h19M12 2.5a16 16 0 0 1 0 19 16 16 0 0 1 0-19"/></svg></span>
            <div><b>Company</b><span><a href="https://raiottech.com" rel="noopener">raiottech.com</a> — RAIOTTECH (Remal AI &amp; IoT)</span></div>
          </li>
          <li>
            <span class="ic" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 21s7-5.6 7-11a7 7 0 1 0-14 0c0 5.4 7 11 7 11Z"/><circle cx="12" cy="10" r="2.6"/></svg></span>
            <div><b>Based in</b><span>Amman, Jordan · Regional presence: The Garage, Riyadh, Saudi Arabia</span></div>
          </li>
          <li>
            <span class="ic" aria-hidden="true"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9.5"/><path d="M12 6.5V12l3.5 2"/></svg></span>
            <div><b>Working hours</b><span>Sunday to Thursday, GMT+3 · flexible for GCC and European time zones</span></div>
          </li>
        </ul>
      </div>

      <form class="form" id="contact-form" action="https://formsubmit.co/8af20102b959b5c7ff4e8e7a6267fc53" method="POST">
        <input type="hidden" name="_subject" value="New enquiry from mohammadalabra.space">
        <input type="hidden" name="_template" value="table">
        <input type="hidden" name="_captcha" value="false">
        <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
        <div class="field"><label for="f-name">Your name</label><input id="f-name" name="name" type="text" required autocomplete="name" placeholder="Full name"></div>
        <div class="field"><label for="f-email">Email</label><input id="f-email" name="email" type="email" required autocomplete="email" placeholder="you@company.com"></div>
        <div class="field"><label for="f-org">Company <span style="font-weight:400;text-transform:none;letter-spacing:0">(optional)</span></label><input id="f-org" name="company" type="text" autocomplete="organization" placeholder="Organisation name"></div>
        <div class="field"><label for="f-type">What is this about?</label>
          <select id="f-type" name="enquiry_type">
            <option>Project or consulting enquiry</option><option>Full-time role</option><option>Contract role</option>
            <option>Freelance engagement</option><option>Partnership</option><option>Something else</option>
          </select></div>
        <div class="field"><label for="f-msg">Message</label><textarea id="f-msg" name="message" required placeholder="What are you building, and what do you need? Arabic or English."></textarea></div>
        <button class="btn btn-primary" type="submit" id="f-send">Send message</button>
        <p class="formnote">No phone number or email address is published on this site — this form is the way to reach me.</p>
        <p class="status" id="f-status" role="status" aria-live="polite"></p>
      </form>
    </div>
  </div>
</section>

<section class="alt">
  <div class="wrap">
    <p class="sec-tag">FAQ</p>
    <h2>Frequently asked questions</h2>
    <div class="faq">
      <details open><summary>Are you available for freelance or full-time work?</summary><div class="ans">Yes — immediately, for full-time employment, fixed-term contracts and freelance engagements, working remotely from Amman, Jordan. Freelance engagements start at 50 US dollars per hour.</div></details>
      <details><summary>Which regions and languages do you work in?</summary><div class="ans">Arabic is my native language and English is at professional working proficiency; I deliver systems, documentation and workshops in both. I am based in Amman and work across GMT+3, serving clients in Jordan and the GCC including Saudi Arabia and the UAE.</div></details>
      <details><summary>What does RAIOTTECH do?</summary><div class="ans">RAIOTTECH (Remal AI &amp; IoT, in Arabic رمال للذكاء الاصطناعي وإنترنت الأشياء) is an artificial intelligence and Internet of Things company I founded in October 2022, based in Amman with a regional presence through incubation at The Garage in Riyadh. It builds agentic AI systems, Arabic-first AI products, generative-AI governance tooling, computer-vision platforms and AIoT monitoring solutions.</div></details>
      <details><summary>What technologies do you use?</summary><div class="ans">Python and FastAPI; LangGraph, CrewAI and LangChain for agentic AI; retrieval-augmented generation with OpenAI and other LLMs; SQL and BigQuery; TensorFlow, PyTorch and YOLO for vision; Docker; Azure and Google Cloud. Also edge AI, IoT platforms, AutoCAD integration, SIEM and SOAR tooling, and ERP systems including Oracle Fusion, Dynamics AX and Odoo.</div></details>
      <details><summary>Why is there no email address or phone number on the site?</summary><div class="ans">To keep them away from scrapers and spam. The form reaches the same inbox, and I reply from there.</div></details>
    </div>
  </div>
</section>
''' + '</main>\n' + FOOT
write("contact.html", contact)
