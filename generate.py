# -*- coding: utf-8 -*-
"""Generates the whole of mohammadalabra.space next to itself:
every HTML page, the stylesheet, the script and the sitemap.
This file is the single source of truth for the site."""
import os, json
OUT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://www.mohammadalabra.space"
TODAY = "2026-12-25"

CSS = r"""/* mohammadalabra.space - shared stylesheet */
:root{
  --ink:#0f1c18; --ink2:#35473f; --muted:#6d807a;
  --bg:#fbfaf7; --surface:#fff; --sand:#f4efe6; --line:#e6e2d9;
  --accent:#0d6b57; --accent2:#19a383; --accent3:#c9a227;
  --dark:#0a1411; --dark2:#122520;
  --radius:18px; --maxw:1120px;
  --shadow:0 1px 2px rgba(15,28,24,.05), 0 10px 32px -12px rgba(15,28,24,.14);
  --serif:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,"Times New Roman",serif;
  --sans:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,"Noto Sans Arabic",sans-serif;
  --mono:ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,monospace;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--sans);
  font-size:17px;line-height:1.68;-webkit-font-smoothing:antialiased;overflow-x:hidden}
img,svg{max-width:100%;display:block}
a{color:var(--accent);text-decoration:none}
a:hover{text-decoration:underline}
h1,h2,h3{font-family:var(--serif);line-height:1.16;letter-spacing:-.015em;margin:0}
h1{font-size:clamp(2rem,6vw,3.1rem)}
h2{font-size:clamp(1.55rem,4.2vw,2.3rem)}
h3{font-size:1.14rem;letter-spacing:-.005em}
p{margin:0 0 1.05em}
.wrap{max-width:var(--maxw);margin:0 auto;padding:0 22px}
.skip{position:absolute;width:1px;height:1px;margin:-1px;padding:0;border:0;
  overflow:hidden;clip:rect(0 0 0 0);clip-path:inset(50%);white-space:nowrap}
.skip:focus{position:fixed;width:auto;height:auto;margin:0;clip:auto;clip-path:none;
  left:14px;top:14px;z-index:99;background:var(--accent);color:#fff;padding:10px 16px;border-radius:9px}
:focus-visible{outline:3px solid var(--accent2);outline-offset:3px;border-radius:5px}

/* ---------- navigation ---------- */
.nav{position:sticky;top:0;z-index:50;background:rgba(251,250,247,.92);
  backdrop-filter:saturate(170%) blur(14px);border-bottom:1px solid var(--line)}
.nav .wrap{display:flex;align-items:center;gap:16px;min-height:64px;position:relative}
.brand{font-family:var(--serif);font-weight:700;font-size:1.04rem;color:var(--ink);
  display:flex;align-items:center;gap:10px;flex:0 0 auto}
.brand:hover{text-decoration:none}
.brand i{width:30px;height:30px;border-radius:9px;display:grid;place-items:center;
  background:linear-gradient(140deg,var(--accent2),var(--accent));color:#fff;
  font-style:normal;font-size:.72rem;font-weight:700;letter-spacing:.03em;flex:0 0 auto}
.navlinks{display:flex;gap:2px;margin-left:auto;align-items:center}
.navlinks a{color:var(--ink2);font-size:.88rem;font-weight:500;padding:9px 12px;
  border-radius:9px;white-space:nowrap}
.navlinks a:hover{background:var(--sand);color:var(--accent);text-decoration:none}
.navlinks a[aria-current="page"]{color:var(--accent);background:var(--sand);font-weight:650}
.navtoggle{display:none;margin-left:auto;background:none;border:1px solid var(--line);
  border-radius:10px;width:46px;height:42px;cursor:pointer;align-items:center;
  justify-content:center;color:var(--ink);padding:0}
.navtoggle span{display:block;width:20px;height:2px;background:currentColor;position:relative}
.navtoggle span::before,.navtoggle span::after{content:"";position:absolute;left:0;
  width:20px;height:2px;background:currentColor;transition:transform .2s,top .2s}
.navtoggle span::before{top:-6px}
.navtoggle span::after{top:6px}
.navtoggle[aria-expanded="true"] span{background:transparent}
.navtoggle[aria-expanded="true"] span::before{top:0;transform:rotate(45deg)}
.navtoggle[aria-expanded="true"] span::after{top:0;transform:rotate(-45deg)}

@media (max-width:860px){
  .navtoggle{display:flex}
  .navlinks{position:absolute;top:100%;left:0;right:0;flex-direction:column;
    align-items:stretch;gap:0;background:var(--surface);border:1px solid var(--line);
    border-radius:0 0 16px 16px;box-shadow:var(--shadow);padding:8px;margin:0;display:none}
  .navlinks.open{display:flex}
  .navlinks a{padding:13px 14px;font-size:1rem;border-radius:10px}
}

/* ---------- hero ---------- */
.hero{position:relative;background:var(--dark);color:#eef4f1;overflow:hidden;
  padding:clamp(48px,9vw,96px) 0 clamp(52px,9vw,100px)}
.hero-art{position:absolute;inset:0;pointer-events:none}
.hero .wrap{position:relative;z-index:2}
.hero h1{color:#fff;margin-bottom:6px}
.eyebrow{display:inline-flex;align-items:center;gap:9px;font-size:.72rem;font-weight:700;
  letter-spacing:.15em;text-transform:uppercase;color:#7fdcc0;margin:0 0 20px}
.eyebrow::before{content:"";width:24px;height:1px;background:#7fdcc0;opacity:.6}
.arname{font-size:clamp(1rem,3.4vw,1.25rem);color:#8fb3a8;margin:0 0 18px;
  direction:rtl;text-align:left;font-weight:500}
.role{font-size:clamp(.98rem,2.6vw,1.14rem);color:#cfe3dc;font-weight:500;max-width:46ch;margin-bottom:18px}
.lede{color:#a9c4bc;max-width:60ch;font-size:1.01rem;margin-bottom:26px}
.chips{display:flex;flex-wrap:wrap;gap:8px;list-style:none;padding:0;margin:0 0 28px}
.chips li{font-size:.79rem;color:#bcd8cf;border:1px solid rgba(127,220,192,.26);
  background:rgba(127,220,192,.07);padding:5px 13px;border-radius:999px}
.avatar{width:120px;height:120px;border-radius:28px;overflow:hidden;margin-bottom:24px;
  background:linear-gradient(145deg,var(--accent2),var(--accent));
  box-shadow:0 0 0 1px rgba(255,255,255,.16),0 22px 54px -18px rgba(0,0,0,.9)}
.avatar img{width:100%;height:100%;object-fit:cover}

/* page header (inner pages) */
.phead{background:var(--dark);color:#eef4f1;padding:clamp(40px,7vw,66px) 0 clamp(36px,6vw,56px);
  position:relative;overflow:hidden}
.phead .wrap{position:relative;z-index:2}
.phead h1{color:#fff;font-size:clamp(1.9rem,5.4vw,2.8rem)}
.phead p{color:#a9c4bc;max-width:62ch;margin:14px 0 0;font-size:1.01rem}
.crumb{font-size:.8rem;color:#6f998c;margin:0 0 12px}
.crumb a{color:#7fdcc0}

/* ---------- buttons ---------- */
.cta{display:flex;flex-wrap:wrap;gap:11px}
.btn{display:inline-flex;align-items:center;gap:9px;font-size:.93rem;font-weight:600;
  padding:12px 22px;border-radius:11px;border:1px solid transparent;cursor:pointer;
  transition:transform .15s ease,box-shadow .15s ease;font-family:inherit}
.btn:hover{text-decoration:none;transform:translateY(-1px)}
.btn-primary{background:linear-gradient(140deg,var(--accent2),var(--accent));color:#fff;
  box-shadow:0 8px 24px -8px rgba(25,163,131,.6)}
.btn-ghost{background:rgba(255,255,255,.05);color:#dceae5;border-color:rgba(255,255,255,.2)}
.btn-ghost:hover{background:rgba(255,255,255,.1)}
.btn-line{background:var(--surface);color:var(--accent);border-color:var(--line)}

/* ---------- ticker ---------- */
.band{background:var(--dark2);color:#9dc0b6;border-top:1px solid rgba(255,255,255,.07);
  padding:15px 0;overflow:hidden;white-space:nowrap}
.band-track{display:inline-flex;gap:38px;animation:slide 44s linear infinite}
.band-track span{font-size:.78rem;letter-spacing:.11em;text-transform:uppercase;font-weight:600}
.band-track span::after{content:"\25E6";margin-left:38px;color:#2f6b5b}
@keyframes slide{from{transform:translateX(0)}to{transform:translateX(-50%)}}
@media (prefers-reduced-motion:reduce){.band-track{animation:none}}

/* ---------- sections ---------- */
section{padding:clamp(46px,7vw,80px) 0}
.sec-tag{font-size:.71rem;font-weight:700;letter-spacing:.16em;text-transform:uppercase;
  color:var(--accent);margin:0 0 10px}
.sec-intro{color:var(--ink2);max-width:66ch;margin-top:14px;font-size:1.02rem}
.alt{background:var(--sand)}

/* ---------- grids ---------- */
.glance{display:grid;gap:1px;background:var(--line);border:1px solid var(--line);
  border-radius:var(--radius);overflow:hidden;margin-top:32px;
  grid-template-columns:repeat(auto-fit,minmax(248px,1fr))}
.glance div{background:var(--surface);padding:19px 21px}
.glance dt{font-size:.7rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;
  color:var(--accent);margin-bottom:6px}
.glance dd{margin:0;font-size:.94rem;color:var(--ink2);line-height:1.6}

.pillars{display:grid;gap:18px;margin-top:34px;grid-template-columns:repeat(auto-fit,minmax(244px,1fr))}
.pillar{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);
  padding:23px 21px;box-shadow:var(--shadow)}
.pillar .ic{width:44px;height:44px;border-radius:12px;background:var(--sand);
  display:grid;place-items:center;margin-bottom:14px;color:var(--accent)}
.pillar h3{margin-bottom:8px}
.pillar p{font-size:.92rem;color:var(--ink2);margin:0}

.cards{display:grid;gap:20px;margin-top:34px;grid-template-columns:repeat(auto-fit,minmax(300px,1fr))}
.card{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);
  overflow:hidden;display:flex;flex-direction:column;box-shadow:var(--shadow);
  transition:transform .2s ease,box-shadow .2s ease}
.card:hover{transform:translateY(-3px);box-shadow:0 1px 2px rgba(15,28,24,.05),0 22px 48px -18px rgba(15,28,24,.28)}
.card figure{margin:0;height:148px;background:linear-gradient(150deg,#0e2a23,#133f33);
  display:grid;place-items:center;overflow:hidden}
.card figure svg{width:100%;height:100%}
.card figure.shot{background:#09201a}
.card figure.shot img{width:100%;height:100%;object-fit:cover;object-position:top center}
.card .body{padding:21px;display:flex;flex-direction:column;flex:1}
.card h3{margin-bottom:9px;font-size:1.08rem}
.card p{font-size:.92rem;color:var(--ink2);margin:0 0 14px}
.stack{display:flex;flex-wrap:wrap;gap:6px;list-style:none;padding:0;margin:auto 0 0}
.stack li{font-family:var(--mono);font-size:.68rem;color:var(--ink2);background:var(--sand);
  border:1px solid var(--line);padding:3px 9px;border-radius:6px}

.cases{display:grid;gap:20px;margin-top:34px;grid-template-columns:repeat(auto-fit,minmax(320px,1fr))}
.case{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);
  padding:25px 23px;box-shadow:var(--shadow)}
.case .kind{font-family:var(--mono);font-size:.69rem;letter-spacing:.1em;text-transform:uppercase;
  color:var(--accent);margin:0 0 9px}
.case h3{font-size:1.12rem;margin-bottom:4px}
.case .ar-sub{font-size:.89rem;color:var(--muted);margin:0 0 13px;direction:rtl;text-align:left}
.case h4{font-size:.73rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;
  color:var(--muted);margin:15px 0 5px;font-family:var(--sans)}
.case p{font-size:.92rem;color:var(--ink2);margin:0}
.kpis{display:flex;flex-wrap:wrap;gap:7px;list-style:none;padding:0;margin:9px 0 0}
.kpis li{font-size:.77rem;color:var(--ink2);background:var(--sand);
  border:1px solid var(--line);padding:4px 10px;border-radius:7px}
.note{font-size:.85rem;color:var(--muted);margin-top:24px;padding-left:14px;
  border-left:3px solid var(--line);max-width:70ch}

/* ---------- timeline ---------- */
.tl{list-style:none;padding:0;margin:34px 0 0;position:relative}
.tl::before{content:"";position:absolute;left:19px;top:10px;bottom:10px;width:2px;
  background:linear-gradient(var(--accent2),var(--line))}
.tl li{position:relative;padding:0 0 28px 54px}
.tl li:last-child{padding-bottom:0}
.tl .dot{position:absolute;left:10px;top:4px;width:20px;height:20px;border-radius:50%;
  background:var(--surface);border:2px solid var(--accent2);display:grid;place-items:center}
.tl .dot::after{content:"";width:7px;height:7px;border-radius:50%;background:var(--accent2)}
.tl li.past .dot{border-color:var(--line)}
.tl li.past .dot::after{background:var(--muted)}
.tl .when{font-family:var(--mono);font-size:.75rem;color:var(--accent);margin:0 0 4px;font-weight:600}
.tl li.past .when{color:var(--muted)}
.tl h3{margin-bottom:2px}
.tl .org{font-size:.89rem;color:var(--ink2);font-weight:600;margin:0 0 7px}
.tl .what{font-size:.92rem;color:var(--muted);margin:0;max-width:68ch}

/* ---------- skills / awards ---------- */
.skillgrid{display:grid;gap:20px;margin-top:34px;grid-template-columns:repeat(auto-fit,minmax(272px,1fr))}
.skillset{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);padding:21px}
.skillset h3{font-size:.99rem;margin-bottom:13px;display:flex;align-items:center;gap:9px}
.skillset h3 svg{color:var(--accent);flex:0 0 auto}
.tags{display:flex;flex-wrap:wrap;gap:7px;list-style:none;padding:0;margin:0}
.tags li{font-size:.81rem;color:var(--ink2);background:var(--sand);
  border:1px solid var(--line);padding:4px 11px;border-radius:999px}
.awards{display:grid;gap:18px;margin-top:34px;grid-template-columns:repeat(auto-fit,minmax(270px,1fr))}
.award{background:var(--surface);border:1px solid var(--line);
  border-left:3px solid var(--accent3);border-radius:12px;padding:20px}
.award .yr{font-family:var(--mono);font-size:.74rem;color:var(--accent3);font-weight:700;margin-bottom:6px}
.award h3{font-size:.99rem;margin-bottom:7px}
.award p{font-size:.89rem;color:var(--ink2);margin:0}

/* ---------- arabic ---------- */
.ar{direction:rtl;text-align:right}
.ar h1,.ar h2,.ar h3{font-family:var(--sans);font-weight:800;line-height:1.45}
.ar p,.ar li{line-height:1.95}
.ar .sec-tag{letter-spacing:0}
.ar ul{padding-right:1.1em;padding-left:0;color:var(--ink2)}
.ar li{margin-bottom:9px}
.ar .note{border-left:0;border-right:3px solid var(--line);padding-left:0;padding-right:14px}

/* ---------- forms ---------- */
.contact-grid{display:grid;gap:28px;margin-top:34px;grid-template-columns:1fr}
@media(min-width:900px){.contact-grid{grid-template-columns:1fr 1.15fr;gap:44px}}
.form{background:var(--surface);border:1px solid var(--line);border-radius:var(--radius);
  padding:25px;box-shadow:var(--shadow)}
.field{margin-bottom:16px}
.field label{display:block;font-size:.79rem;font-weight:700;letter-spacing:.04em;
  text-transform:uppercase;color:var(--ink2);margin-bottom:6px}
.field input,.field textarea,.field select{width:100%;font:inherit;font-size:1rem;
  color:var(--ink);background:var(--bg);border:1px solid var(--line);border-radius:10px;
  padding:12px 13px;transition:border-color .15s,box-shadow .15s}
.field textarea{min-height:130px;resize:vertical}
.field input:focus,.field textarea:focus,.field select:focus{outline:none;
  border-color:var(--accent2);box-shadow:0 0 0 3px rgba(25,163,131,.16)}
.hp{position:absolute!important;width:1px!important;height:1px!important;overflow:hidden!important;clip:rect(0 0 0 0)!important;clip-path:inset(50%)!important}
.form .btn-primary{width:100%;justify-content:center;font-size:1rem;padding:14px}
.formnote{font-size:.79rem;color:var(--muted);margin:14px 0 0;text-align:center}
.status{margin:14px 0 0;padding:12px 14px;border-radius:10px;font-size:.9rem;display:none}
.status.ok{display:block;background:#e7f6f0;border:1px solid #9bd9c3;color:#0b5e49}
.status.err{display:block;background:#fdecec;border:1px solid #f0b4b4;color:#8c2b2b}
.sidelist{list-style:none;padding:0;margin:20px 0 0}
.sidelist li{display:flex;gap:13px;padding:14px 0;border-bottom:1px solid var(--line)}
.sidelist li:last-child{border-bottom:0}
.sidelist .ic{flex:0 0 auto;width:36px;height:36px;border-radius:10px;background:var(--sand);
  display:grid;place-items:center;color:var(--accent)}
.sidelist b{display:block;font-size:.92rem}
.sidelist span{font-size:.87rem;color:var(--muted)}

/* ---------- faq ---------- */
.faq{margin-top:30px;border-top:1px solid var(--line)}
.faq details{border-bottom:1px solid var(--line)}
.faq summary{cursor:pointer;list-style:none;padding:18px 36px 18px 0;position:relative;
  font-family:var(--serif);font-size:1.05rem;font-weight:600;color:var(--ink)}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"";position:absolute;right:6px;top:50%;width:9px;height:9px;
  border-right:2px solid var(--accent);border-bottom:2px solid var(--accent);
  transform:translateY(-70%) rotate(45deg);transition:transform .2s}
.faq details[open] summary::after{transform:translateY(-30%) rotate(225deg)}
.faq .ans{padding:0 0 20px;color:var(--ink2);font-size:.94rem;max-width:76ch}

/* ---------- next-page strip ---------- */
.next{display:grid;gap:16px;margin-top:10px;grid-template-columns:repeat(auto-fit,minmax(250px,1fr))}
.next a{display:block;background:var(--surface);border:1px solid var(--line);
  border-radius:14px;padding:19px 20px;box-shadow:var(--shadow)}
.next a:hover{text-decoration:none;border-color:var(--accent2)}
.next b{display:block;font-family:var(--serif);font-size:1.04rem;color:var(--ink);margin-bottom:4px}
.next span{font-size:.88rem;color:var(--muted)}

/* ---------- footer ---------- */
footer{background:var(--dark);color:#8fb3a8;padding:44px 0 34px;font-size:.9rem}
footer strong{color:#fff}
footer a{color:#7fdcc0}
.fgrid{display:grid;gap:26px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr))}
.fgrid h4{font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;color:#6d9287;
  margin:0 0 10px;font-family:var(--sans);font-weight:700}
.fgrid ul{list-style:none;padding:0;margin:0}
.fgrid li{margin-bottom:7px}
.fbase{margin-top:26px;padding-top:18px;border-top:1px solid rgba(255,255,255,.1);
  font-size:.81rem;color:#6d9287}
"""

JS = r"""(function () {
  var btn = document.querySelector('.navtoggle');
  var menu = document.getElementById('navlinks');
  if (btn && menu) {
    btn.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    menu.addEventListener('click', function (e) {
      if (e.target.tagName === 'A') {
        menu.classList.remove('open');
        btn.setAttribute('aria-expanded', 'false');
      }
    });
  }

  var form = document.getElementById('contact-form');
  if (!form) return;
  var status = document.getElementById('f-status');
  var send = document.getElementById('f-send');

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    status.className = 'status';
    status.textContent = '';
    send.disabled = true;
    var label = send.textContent;
    send.textContent = 'Sending…';

    fetch('https://formsubmit.co/ajax/8af20102b959b5c7ff4e8e7a6267fc53', {
      method: 'POST',
      headers: { 'Accept': 'application/json' },
      body: new FormData(form)
    })
      .then(function (r) { return r.json().catch(function () { return { success: false }; }); })
      .then(function (d) {
        if (d && (d.success === true || d.success === 'true')) {
          form.reset();
          status.className = 'status ok';
          status.textContent = 'Thank you — your message has been sent. I will reply shortly.';
        } else {
          status.className = 'status err';
          status.textContent = 'Sorry, the message could not be sent. Please try again, or reach me on LinkedIn.';
        }
      })
      .catch(function () {
        status.className = 'status err';
        status.textContent = 'Sorry, the message could not be sent. Please try again, or reach me on LinkedIn.';
      })
      .then(function () { send.disabled = false; send.textContent = label; });
  });
})();
"""

NAV = [("index.html","Home"),("about.html","About"),("work.html","Work"),
       ("cases.html","Case studies"),("experience.html","Experience"),
       ("ar.html","العربية"),("contact.html","Contact")]

PERSON_LD = {
 "@context":"https://schema.org","@type":"Person","@id":BASE+"/#person",
 "name":"Mohammad Alabra",
 "alternateName":["محمد العبره"],
 "givenName":"Mohammad","familyName":"Alabra",
 "jobTitle":"Solutions Architect & AI Systems Engineer",
 "description":"Solutions architect and AI systems engineer based in Amman, Jordan. Founder and CTO of RAIOTTECH (Remal AI & IoT).",
 "url":BASE+"/","image":BASE+"/img/portrait.webp",
 "knowsLanguage":[{"@type":"Language","name":"Arabic"},{"@type":"Language","name":"English"}],
 "address":{"@type":"PostalAddress","addressLocality":"Amman","addressCountry":"JO"},
 "alumniOf":{"@type":"CollegeOrUniversity","name":"Yarmouk University",
   "address":{"@type":"PostalAddress","addressLocality":"Irbid","addressCountry":"JO"}},
 "worksFor":{"@type":"Organization","@id":BASE+"/#raiottech","name":"RAIOTTECH",
   "alternateName":["Remal AI & IoT","رمال للذكاء الاصطناعي وإنترنت الأشياء"],
   "url":"https://raiottech.com","foundingDate":"2022-10",
   "address":{"@type":"PostalAddress","addressLocality":"Amman","addressCountry":"JO"},
   "areaServed":["Jordan","Saudi Arabia","United Arab Emirates","Gulf Cooperation Council"]},
 "knowsAbout":["Agentic AI","Generative AI","Large Language Models","Retrieval-Augmented Generation",
   "Natural Language to SQL","Arabic Natural Language Processing","Computer Vision","Face Recognition",
   "CCTV Video Analytics","Edge AI","Internet of Things","AIoT","AI Governance","Solution Architecture",
   "Digital Transformation","ERP","Oracle Fusion","Python","FastAPI","LangGraph","CrewAI"],
 "sameAs":["https://www.linkedin.com/in/mohammadalabra","https://raiottech.com"],
 "contactPoint":{"@type":"ContactPoint","contactType":"business enquiries",
   "url":BASE+"/contact.html","availableLanguage":["Arabic","English"]}
}

ICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'"
        "%3E%3Crect width='64' height='64' rx='14' fill='%230d6b57'/%3E%3Ctext x='32' y='43'"
        " font-family='Georgia,serif' font-size='30' font-weight='700' fill='%23fff'"
        " text-anchor='middle'%3EMA%3C/text%3E%3C/svg%3E")

def head(page, title, desc, extra_ld=None, lang="en", rtl=False):
    ld = json.dumps(PERSON_LD, ensure_ascii=False, indent=1)
    blocks = '<script type="application/ld+json">\n%s\n</script>' % ld
    if extra_ld:
        blocks += '\n<script type="application/ld+json">\n%s\n</script>' % json.dumps(extra_ld, ensure_ascii=False, indent=1)
    canon = BASE + "/" + ("" if page == "index.html" else page)
    return f'''<!DOCTYPE html>
<html lang="{lang}"{' dir="rtl"' if rtl else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="Mohammad Alabra">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<link rel="canonical" href="{canon}">
<meta name="theme-color" content="#0b1512">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="Mohammad Alabra">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{BASE}/img/portrait.webp">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{BASE}/img/portrait.webp">
<link rel="icon" href="{ICON}">
<link rel="stylesheet" href="assets/site.css">
{blocks}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

def nav(page):
    links = "\n".join(
        '      <a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == page else '', t)
        for h, t in NAV)
    return f'''<nav class="nav" aria-label="Main">
  <div class="wrap">
    <a class="brand" href="index.html"><i>MA</i> Mohammad Alabra</a>
    <button class="navtoggle" type="button" aria-expanded="false" aria-controls="navlinks" aria-label="Menu"><span></span></button>
    <div class="navlinks" id="navlinks">
{links}
    </div>
  </div>
</nav>
'''

def phead(crumb, h1, sub):
    return f'''<header class="phead">
  <div class="wrap">
    <p class="crumb"><a href="index.html">Home</a> / {crumb}</p>
    <h1>{h1}</h1>
    <p>{sub}</p>
  </div>
</header>
'''

def nextstrip(items):
    cards = "\n".join('      <a href="%s"><b>%s</b><span>%s</span></a>' % i for i in items)
    return f'''<section>
  <div class="wrap">
    <p class="sec-tag">Keep reading</p>
    <div class="next">
{cards}
    </div>
  </div>
</section>
'''

FOOT = f'''<footer>
  <div class="wrap">
    <div class="fgrid">
      <div>
        <p><strong>Mohammad Alabra</strong><br>Solutions Architect · AI &amp; Machine Learning · Agentic AI · AIoT.<br>Founder &amp; CTO, RAIOTTECH (Remal AI &amp; IoT), Amman, Jordan.</p>
      </div>
      <div>
        <h4>Pages</h4>
        <ul>
          <li><a href="about.html">About</a></li>
          <li><a href="work.html">Work</a></li>
          <li><a href="cases.html">Case studies</a></li>
          <li><a href="experience.html">Experience</a></li>
        </ul>
      </div>
      <div>
        <h4>More</h4>
        <ul>
          <li><a href="ar.html">النسخة العربية</a></li>
          <li><a href="contact.html">Contact</a></li>
          <li><a href="https://www.linkedin.com/in/mohammadalabra" rel="me noopener">LinkedIn</a></li>
          <li><a href="https://raiottech.com" rel="noopener">raiottech.com</a></li>
        </ul>
      </div>
    </div>
    <p class="fbase">Page last updated 25 December 2026. · محمد العبره</p>
  </div>
</footer>
<script src="assets/site.js"></script>
</body>
</html>
'''

def write(page, html):
    with open(os.path.join(OUT, page), "w", encoding="utf-8") as f:
        f.write(html)
    print("%-18s %6d bytes" % (page, len(html.encode())))

HERO_ART = '''  <svg class="hero-art" viewBox="0 0 1200 560" preserveAspectRatio="xMidYMid slice" aria-hidden="true" focusable="false">
    <defs>
      <radialGradient id="gA" cx="50%" cy="50%"><stop offset="0%" stop-color="#19a383" stop-opacity=".55"/><stop offset="100%" stop-color="#19a383" stop-opacity="0"/></radialGradient>
      <radialGradient id="gB" cx="50%" cy="50%"><stop offset="0%" stop-color="#1f7fa8" stop-opacity=".4"/><stop offset="100%" stop-color="#1f7fa8" stop-opacity="0"/></radialGradient>
      <pattern id="gr" width="46" height="46" patternUnits="userSpaceOnUse"><path d="M46 0H0V46" fill="none" stroke="#2e6b5b" stroke-width=".6" stroke-opacity=".3"/></pattern>
      <linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#0a1411" stop-opacity="0"/><stop offset="100%" stop-color="#0a1411" stop-opacity=".95"/></linearGradient>
      <linearGradient id="eg" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#19a383" stop-opacity=".9"/><stop offset="100%" stop-color="#19a383" stop-opacity=".1"/></linearGradient>
    </defs>
    <rect width="1200" height="560" fill="#0a1411"/>
    <rect width="1200" height="560" fill="url(#gr)"/>
    <circle cx="950" cy="130" r="290" fill="url(#gA)"/>
    <circle cx="1140" cy="400" r="240" fill="url(#gB)"/>
    <g stroke="url(#eg)" stroke-width="1.1" fill="none" opacity=".75">
      <path d="M815 110 L930 186 L1058 140"/><path d="M930 186 L905 320 L1030 382"/>
      <path d="M905 320 L790 290 L700 362"/><path d="M1058 140 L1150 252 L1030 382"/>
      <path d="M790 290 L815 110"/><path d="M700 362 L760 466 L905 442"/><path d="M1030 382 L905 442"/>
    </g>
    <g fill="#7fdcc0">
      <circle cx="815" cy="110" r="5"><animate attributeName="r" values="5;8;5" dur="4.5s" repeatCount="indefinite"/></circle>
      <circle cx="930" cy="186" r="7"><animate attributeName="r" values="7;11;7" dur="5.5s" repeatCount="indefinite"/></circle>
      <circle cx="1058" cy="140" r="4"/><circle cx="905" cy="320" r="6"/><circle cx="790" cy="290" r="4"/>
      <circle cx="1150" cy="252" r="5"/><circle cx="1030" cy="382" r="6"/><circle cx="700" cy="362" r="4"/>
      <circle cx="760" cy="466" r="5"/><circle cx="905" cy="442" r="4"/>
    </g>
    <rect width="1200" height="560" fill="url(#fd)"/>
  </svg>
'''

BAND = '''<div class="band" aria-hidden="true">
  <div class="band-track">
    <span>Agentic AI</span><span>Arabic NL&nbsp;&#8594;&nbsp;SQL</span><span>Computer Vision</span><span>AIoT</span><span>AI Governance</span><span>RAG</span><span>Edge AI</span><span>Solution Architecture</span>
    <span>Agentic AI</span><span>Arabic NL&nbsp;&#8594;&nbsp;SQL</span><span>Computer Vision</span><span>AIoT</span><span>AI Governance</span><span>RAG</span><span>Edge AI</span><span>Solution Architecture</span>
  </div>
</div>
'''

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

# ---------------------------------------------------------------- ARABIC
ar = head("ar.html",
  "محمد العبره — مهندس حلول وأنظمة ذكاء اصطناعي، عمّان، الأردن",
  "محمد العبره: مهندس حلول وأنظمة ذكاء اصطناعي ومؤسس شركة رمال للذكاء الاصطناعي وإنترنت الأشياء (RAIOTTECH) في عمّان — ذكاء اصطناعي وكيلي، ولغة طبيعية عربية إلى SQL، ورؤية حاسوبية، وإنترنت أشياء.",
  lang="ar", rtl=True)
ar += nav("ar.html")
ar += '''<header class="phead ar">
  <div class="wrap">
    <p class="crumb"><a href="index.html">English</a> / بالعربية</p>
    <h1>محمد العبره</h1>
    <p>مهندس حلول وأنظمة ذكاء اصطناعي، ومؤسس والرئيس التقني لشركة رمال للذكاء الاصطناعي وإنترنت الأشياء (RAIOTTECH) في عمّان، الأردن.</p>
  </div>
</header>
<main id="main">
<section>
  <div class="wrap ar">
    <p class="sec-tag">نبذة</p>
    <h2>من أنا</h2>
    <p><strong>محمد العبره</strong> مهندس حلول وأنظمة ذكاء اصطناعي، ومؤسس والرئيس التقني لشركة <strong>رمال للذكاء الاصطناعي وإنترنت الأشياء (RAIOTTECH)</strong> ومقرّها عمّان في الأردن، وهي محتضنة في <strong>«الجراج» (The Garage)</strong> بمدينة الرياض في المملكة العربية السعودية.</p>
    <p>أمتلك أكثر من عشرين عاماً من الخبرة في تقنية المعلومات، منها نحو خمس سنوات في حلول الذكاء الاصطناعي وتعلّم الآلة، ونحو أربع سنوات في الذكاء الاصطناعي التوليدي، وخمس عشرة سنة في إدارة المشاريع وقيادة الفرق والتحول الرقمي. وأنا حاصل على بكالوريوس نظم المعلومات الحاسوبية من جامعة اليرموك عام 2005.</p>
    <p>أبني أنظمة ذكاء اصطناعي تعمل في بيئة الإنتاج، لا عروضاً توضيحية. وعملي يقع عند النقطة التي يتحوّل فيها نموذج لغوي أو قاعدة بيانات أو بثّ كاميرا أو شبكة مستشعرات إلى نظام تعتمد عليه المؤسسة كل يوم — بصلاحيات وصول، وقابلية تدقيق، ودعم للغة العربية، وبمسؤول يستطيع أن يشرح كيف نشأت كل إجابة.</p>
  </div>
</section>

<section class="alt">
  <div class="wrap ar">
    <p class="sec-tag">مجالات الخبرة</p>
    <h2>أربعة محاور</h2>
    <ul>
      <li><strong>الذكاء الاصطناعي الوكيلي (Agentic AI)</strong> — بناء مسارات عمل ذكية بأطر LangGraph وCrewAI تنفّذ مهامّ تشغيلية فعلية في مكاتب خدمات تقنية المعلومات والمشتريات وتهيئة الموظفين الجدد، لا أن تكتفي بالإجابة.</li>
      <li><strong>تحويل اللغة الطبيعية العربية إلى استعلامات SQL</strong> — منصّة AIBI Flow التي تحوّل السؤال العربي أو الإنجليزي إلى استعلام صحيح ولوحة مؤشرات، لا إلى إجابة نصية قد تكون خاطئة.</li>
      <li><strong>حوكمة وأمن الذكاء الاصطناعي التوليدي</strong> — منصّة AI Guard للحماية من حقن التعليمات، وإخفاء البيانات الشخصية، وضبط صلاحيات الوصول، وسجلّات التدقيق التي تجعل أي نشر للذكاء الاصطناعي قابلاً للمراجعة.</li>
      <li><strong>الرؤية الحاسوبية وإنترنت الأشياء (AIoT)</strong> — التعرّف على الوجوه وإدارة المكتبات المرجعية وتحليلات كاميرات المراقبة وكشف السرقة في المتاجر، وشبكات المستشعرات وكفاءة الطاقة والصيانة التنبّؤية والتحليل على الحافة.</li>
    </ul>
  </div>
</section>

<section>
  <div class="wrap ar">
    <p class="sec-tag">معلومات أساسية</p>
    <h2>باختصار</h2>
    <dl class="glance">
      <div><dt>الاسم</dt><dd>محمد العبره · Mohammad Alabra</dd></div>
      <div><dt>الدور الحالي</dt><dd>المؤسس والرئيس التقني، رمال للذكاء الاصطناعي وإنترنت الأشياء، منذ أكتوبر 2022</dd></div>
      <div><dt>المقر</dt><dd>عمّان، الأردن — العمل عن بُعد بتوقيت GMT+3</dd></div>
      <div><dt>الأسواق</dt><dd>الأردن ودول مجلس التعاون الخليجي، مع حضور في الرياض عبر «الجراج»</dd></div>
      <div><dt>الخبرة</dt><dd>أكثر من عشرين عاماً في تقنية المعلومات، منها خمس في الذكاء الاصطناعي وتعلّم الآلة</dd></div>
      <div><dt>التعليم</dt><dd>بكالوريوس نظم المعلومات الحاسوبية، جامعة اليرموك، 2005</dd></div>
      <div><dt>اللغات</dt><dd>العربية (اللغة الأم)، الإنجليزية (إتقان مهني)</dd></div>
      <div><dt>الإتاحة</dt><dd>متاح فوراً للعمل بدوام كامل أو بعقود أو بشكل حر، عن بُعد أو هجين</dd></div>
      <div><dt>أتعاب العمل الحر</dt><dd>تبدأ من 50 دولاراً أمريكياً للساعة؛ وتُناقش الشروط الأخرى مباشرة</dd></div>
    </dl>
    <p class="note">للتواصل، استخدم <a href="contact.html">نموذج التواصل</a> في هذه الصفحة. لا يُنشر بريد إلكتروني ولا رقم هاتف على هذا الموقع.</p>
  </div>
</section>

<section class="alt">
  <div class="wrap ar">
    <p class="sec-tag">تابع القراءة</p>
    <h2>صفحات أخرى</h2>
    <div class="next">
      <a href="work.html"><b>المنتجات والمنصّات</b><span>ثمانية أنظمة ذكاء اصطناعي بنيتُها في رمال</span></a>
      <a href="cases.html"><b>دراسات الحالة</b><span>مشروعان: من المشكلة إلى طريقة قياس النجاح</span></a>
      <a href="experience.html"><b>الخبرات والمهارات</b><span>عشرون عاماً، دوراً بدور</span></a>
      <a href="contact.html"><b>تواصل معي</b><span>أخبرني بما تبنيه أو تبحث عنه</span></a>
    </div>
  </div>
</section>
</main>
''' + FOOT
write("ar.html", ar)

# ---------------------------------------------------------------- SITEMAP
pages = [("", "1.0"), ("about.html", "0.8"), ("work.html", "0.9"), ("cases.html", "0.8"),
         ("experience.html", "0.8"), ("ar.html", "0.8"), ("contact.html", "0.7")]
sm = ['<?xml version="1.0" encoding="UTF-8"?>',
      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
for p, pr in pages:
    sm += ['  <url>', '    <loc>%s/%s</loc>' % (BASE, p),
           '    <lastmod>%s</lastmod>' % TODAY,
           '    <changefreq>monthly</changefreq>',
           '    <priority>%s</priority>' % pr, '  </url>']
sm.append('</urlset>')
write("sitemap.xml", "\n".join(sm) + "\n")

# ---------------------------------------------------------------- ASSETS
os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
for name, body in (("assets/site.css", CSS), ("assets/site.js", JS)):
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(body)
    print("%-18s %6d bytes" % (name, len(body.encode())))
