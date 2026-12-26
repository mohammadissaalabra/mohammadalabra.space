# -*- coding: utf-8 -*-
"""Shared shell for mohammadalabra.space: stylesheet, script, navigation,
page head, footers and structured data. The pages themselves live in
generate.py, which imports this module. Run generate.py, not this file."""
import os, json
OUT = os.path.dirname(os.path.abspath(__file__))
BASE = "https://www.mohammadalabra.space"
TODAY = "2026-12-25"
# Cloudflare Turnstile site key (public). Empty = widget off, honeypot
# and the timing check still run. Paste the key from the Cloudflare
# dashboard between the quotes to switch the widget on everywhere.
TURNSTILE_SITE_KEY = "0x4AAAAAAHCCgwn2AfRRau8S"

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
.navlinks a.lang{border:1px solid var(--line);margin-left:6px;font-weight:650;color:var(--accent)}
[dir="rtl"] .navlinks a.lang{margin-left:0;margin-right:6px}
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
  .navlinks a.lang{margin:6px 0 0;text-align:center;background:var(--sand)}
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
.ts{margin:0 0 14px;min-height:0}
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
  var openedAt = Date.now();
  var ar = document.documentElement.lang === 'ar';

  var T = ar ? {
    sending: 'جارٍ الإرسال…',
    tooFast: 'لحظة من فضلك، ثم أرسل مرة أخرى.',
    needCheck: 'أكمل فحص الأمان أولاً.',
    ok: 'شكراً لك — وصلت رسالتك وسأردّ قريباً.',
    err: 'تعذّر إرسال الرسالة. أعد المحاولة، أو تواصل معي عبر LinkedIn.'
  } : {
    sending: 'Sending…',
    tooFast: 'Just a moment, then send again.',
    needCheck: 'Please complete the security check first.',
    ok: 'Thank you — your message has been sent. I will reply shortly.',
    err: 'Sorry, the message could not be sent. Please try again, or reach me on LinkedIn.'
  };

  // Turnstile: only when a site key is configured in shell.py. The widget is
  // inserted here rather than in the page markup so the key lives in one place.
  var tsTag = document.querySelector('script[src*="challenges.cloudflare.com/turnstile"]');
  var tsKey = tsTag && tsTag.getAttribute('data-sitekey');
  var hasTurnstile = !!tsKey;
  if (hasTurnstile) {
    var holder = document.createElement('div');
    holder.className = 'ts';
    send.parentNode.insertBefore(holder, send);
    var waits = 0;
    var poll = setInterval(function () {
      if (window.turnstile) {
        clearInterval(poll);
        try { window.turnstile.render(holder, { sitekey: tsKey }); }
        catch (x) { hasTurnstile = false; }
      } else if (++waits > 50) {          // Cloudflare blocked or offline:
        clearInterval(poll);              // never lock a real person out of the form
        hasTurnstile = false;
      }
    }, 200);
  }

  function fail(msg) {
    status.className = 'status err';
    status.textContent = msg;
  }

  form.addEventListener('submit', function (e) {
    e.preventDefault();
    status.className = 'status';
    status.textContent = '';

    // A real person needs longer than this to read the form and write a message.
    if (Date.now() - openedAt < 3500) { fail(T.tooFast); return; }

    if (hasTurnstile) {
      var tok = form.querySelector('[name="cf-turnstile-response"]');
      if (!tok || !tok.value) { fail(T.needCheck); return; }
    }

    send.disabled = true;
    var label = send.textContent;
    send.textContent = T.sending;

    fetch('https://formsubmit.co/ajax/8af20102b959b5c7ff4e8e7a6267fc53', {
      method: 'POST',
      headers: { 'Accept': 'application/json' },
      body: new FormData(form)
    })
      .then(function (r) { return r.json().catch(function () { return { success: false }; }); })
      .then(function (d) {
        if (d && (d.success === true || d.success === 'true')) {
          form.reset();
          openedAt = Date.now();
          if (window.turnstile) { try { window.turnstile.reset(); } catch (x) {} }
          status.className = 'status ok';
          status.textContent = T.ok;
        } else {
          fail(T.err);
        }
      })
      .catch(function () { fail(T.err); })
      .then(function () { send.disabled = false; send.textContent = label; });
  });
})();
"""

NAV = [("index.html","Home"),("about.html","About"),("work.html","Work"),
       ("cases.html","Case studies"),("experience.html","Experience"),
       ("blog.html","Writing"),("contact.html","Contact")]

# every page and its counterpart in the other language
ALT = {"index.html":"ar.html", "about.html":"ar-about.html", "work.html":"ar-work.html",
       "cases.html":"ar-cases.html", "experience.html":"ar-experience.html",
       "contact.html":"ar-contact.html", "blog.html":"ar-blog.html"}
ALT.update({v: k for k, v in list(ALT.items())})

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
    turnstile = ""
    if TURNSTILE_SITE_KEY and page in ("contact.html", "ar-contact.html"):
        turnstile = ('\n<script src="https://challenges.cloudflare.com/turnstile/v0/api.js'
                     '?render=explicit" data-sitekey="%s" async defer></script>'
                     % TURNSTILE_SITE_KEY)
    other = ALT.get(page)
    alts = ""
    if other:
        here = "ar" if rtl else "en"
        there = "en" if rtl else "ar"
        ohref = BASE + "/" + ("" if other == "index.html" else other)
        alts = ('\n<link rel="alternate" hreflang="%s" href="%s">'
                '\n<link rel="alternate" hreflang="%s" href="%s">'
                '\n<link rel="alternate" hreflang="x-default" href="%s">'
                % (here, canon, there, ohref,
                   canon if here == "en" else ohref))
    return f'''<!DOCTYPE html>
<html lang="{lang}"{' dir="rtl"' if rtl else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="Mohammad Alabra">
<meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large">
<link rel="canonical" href="{canon}">{alts}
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
<link rel="stylesheet" href="assets/site.css">{turnstile}
{blocks}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
'''

NAV_AR = [("ar.html","الرئيسية"),("ar-about.html","نبذة"),("ar-work.html","المنتجات"),
          ("ar-cases.html","دراسات الحالة"),("ar-experience.html","الخبرات"),
          ("ar-blog.html","مقالات"),("ar-contact.html","تواصل")]

def nav(page, ar=False):
    links = "\n".join(
        '      <a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h == page else '', t)
        for h, t in (NAV_AR if ar else NAV))
    other = ALT.get(page, "ar.html" if not ar else "index.html")
    links += '\n      <a class="lang" href="%s" lang="%s" hreflang="%s">%s</a>' % (
        other, "en" if ar else "ar", "en" if ar else "ar",
        "English" if ar else "العربية")
    home = "ar.html" if ar else "index.html"
    brandname = "محمد العبره" if ar else "Mohammad Alabra"
    label = "القائمة" if ar else "Menu"
    return f'''<nav class="nav" aria-label="Main">
  <div class="wrap">
    <a class="brand" href="{home}"><i>MA</i> {brandname}</a>
    <button class="navtoggle" type="button" aria-expanded="false" aria-controls="navlinks" aria-label="{label}"><span></span></button>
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
          <li><a href="experience.html">Experience</a></li><li><a href="blog.html">Writing</a></li>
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

FOOT_AR = '''<footer dir="rtl">
  <div class="wrap">
    <div class="fgrid">
      <div>
        <p><strong>محمد العبره</strong><br>مهندس حلول · ذكاء اصطناعي وتعلّم آلة · ذكاء اصطناعي وكيلي · إنترنت الأشياء الذكي.<br>المؤسس والرئيس التقني، رمال للذكاء الاصطناعي وإنترنت الأشياء، عمّان، الأردن.</p>
      </div>
      <div>
        <h4>الصفحات</h4>
        <ul>
          <li><a href="ar-about.html">نبذة</a></li>
          <li><a href="ar-work.html">المنتجات والمنصّات</a></li>
          <li><a href="ar-cases.html">دراسات الحالة</a></li>
          <li><a href="ar-experience.html">الخبرات والمهارات</a></li><li><a href="ar-blog.html">مقالات</a></li>
        </ul>
      </div>
      <div>
        <h4>روابط</h4>
        <ul>
          <li><a href="index.html">English version</a></li>
          <li><a href="ar-contact.html">تواصل معي</a></li>
          <li><a href="https://www.linkedin.com/in/mohammadalabra" rel="me noopener">LinkedIn</a></li>
          <li><a href="https://raiottech.com" rel="noopener">raiottech.com</a></li>
        </ul>
      </div>
    </div>
    <p class="fbase">آخر تحديث للصفحة: 25 كانون الأول (ديسمبر) 2026 · محمد العبره</p>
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


# ---------------------------------------------------------------- ASSETS
def write_assets():
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    for name, body in (("assets/site.css", CSS), ("assets/site.js", JS)):
        with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
            f.write(body)
        print("%-18s %6d bytes" % (name, len(body.encode())))
