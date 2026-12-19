#!/usr/bin/env python3
"""Sev error-ads generator — Sven brief 2026-12-18. Staged only."""
import os, html
ROOT = os.path.dirname(os.path.abspath(__file__))
PAGES = os.path.join(ROOT, "pages")
os.makedirs(PAGES, exist_ok=True)

CSS = """
*{box-sizing:border-box;margin:0;padding:0}
:root{--cream:#fff6e3;--ink:#20242b;--org:#f26522;--red:#e1251b;--grn:#007a3d;--yel:#ffc72c;--blu:#1b4f9c;--pink:#ff8fb2}
body{background:var(--cream);color:var(--ink);font-family:"Arial Black",Arial,Helvetica,sans-serif;-webkit-text-size-adjust:100%}
.stripes{height:26px;background:linear-gradient(180deg,var(--org) 0 33%,var(--red) 33% 66%,var(--grn) 66% 100%)}
header{padding:14px 16px 4px;display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
.logo{font-size:30px;letter-spacing:-1px}.logo b{color:var(--red)}.logo i{color:var(--grn);font-style:normal}
.open{font-family:Arial;font-weight:bold;font-size:13px;background:var(--ink);color:var(--yel);padding:8px 12px;border-radius:999px}
main{max-width:980px;margin:0 auto;padding:10px 16px 40px}
.code{font-size:clamp(90px,26vw,210px);line-height:.9;letter-spacing:-6px;color:var(--red);text-shadow:6px 6px 0 var(--yel),12px 12px 0 var(--grn)}
h1{font-size:clamp(26px,6vw,46px);line-height:1.05;text-transform:uppercase;margin:10px 0}
.sub{font-family:Georgia,serif;font-size:clamp(16px,3.4vw,21px);line-height:1.45;max-width:62ch}
.hero{display:grid;gap:18px;margin:14px 0}
@media(min-width:760px){.hero{grid-template-columns:1.2fr .8fr;align-items:center}}
.burst{position:relative;background:var(--yel);border:4px solid var(--ink);padding:26px 18px;text-align:center;transform:rotate(-3deg);box-shadow:8px 8px 0 var(--ink);cursor:pointer;min-height:48px}
.burst .big{font-size:clamp(34px,8vw,56px);color:var(--red)}
.burst p{font-family:Arial;font-weight:bold;font-size:14px;margin-top:6px}
.burst:active{transform:rotate(2deg) scale(.98)}
.shelf{display:grid;gap:14px;margin:22px 0}
@media(min-width:640px){.shelf{grid-template-columns:repeat(3,1fr)}}
.card{background:#fff;border:3px solid var(--ink);box-shadow:6px 6px 0 var(--ink);padding:16px}
.card h2{font-size:18px;text-transform:uppercase;margin-bottom:8px}
.card p{font-family:Georgia,serif;font-size:15px;line-height:1.5}
.price{display:inline-block;background:var(--red);color:#fff;font-size:22px;padding:4px 12px;transform:rotate(-2deg);margin:10px 0 4px}
.talker{background:var(--yel);border:3px dashed var(--ink);padding:14px 16px;font-family:Arial;font-weight:bold;font-size:16px;margin:18px 0;transform:rotate(-.6deg)}
.candy{display:flex;gap:10px;flex-wrap:wrap;margin:16px 0}
.candy span{width:52px;height:52px;border-radius:50%;border:3px solid var(--ink);display:grid;place-items:center;font-size:20px;color:#fff;text-shadow:1px 1px 0 var(--ink)}
.cta{display:inline-flex;align-items:center;min-height:56px;background:var(--grn);color:#fff;text-decoration:none;font-size:19px;padding:14px 26px;border:4px solid var(--ink);box-shadow:6px 6px 0 var(--ink);text-transform:uppercase}
.cta:active{transform:translate(3px,3px);box-shadow:3px 3px 0 var(--ink)}
footer{font-family:Arial;font-size:12px;line-height:1.6;color:#555;border-top:3px solid var(--ink);padding:16px;max-width:980px;margin:0 auto}
.denim{background:#2c4a73;color:#eef3fa}.denim .logo i{color:#7fd6a4}.denim .logo{color:#eef3fa}.denim footer{color:#c7d6ea;border-color:#16283f}.denim .sub,.denim .card p{font-family:Georgia,serif}
.denim .card{background:#35567f;color:#eef3fa;border-color:#16283f;box-shadow:6px 6px 0 #16283f}
.stitch{border:3px dashed var(--org);padding:14px;margin:16px 0;font-family:Arial;font-weight:bold}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
"""

JS = """
document.querySelectorAll('.burst').forEach(function(b){var n=0;b.addEventListener('click',function(){n++;var t=b.querySelector('.tap');if(t)t.textContent='Tapped '+n+' time'+(n>1?'s':'')+' — still a deal.';});});
"""

def page(code, title, headline, sub, burst_big, burst_small, cards, talker, fine, cls=""):
    cards_html = "".join(
        f'<article class="card"><h2>{h}</h2><p>{p}</p><span class="price">{pr}</span></article>'
        for h, p, pr in cards)
    candy = "".join(f'<span style="background:{c}">{ch}</span>' for c, ch in
                    [("#e1251b","S"),("#f26522","E"),("#ffc72c","V"),("#007a3d","!"),("#1b4f9c","7"),("#ff8fb2","★")])
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{code} — {html.escape(title)} · THE SEV</title><style>{CSS}</style></head>
<body class="{cls}"><div class="stripes"></div>
<header><div class="logo">THE <b>SEV</b> <i>R-P-E-E</i></div><div class="open">OPEN 24 HOURS · ERROR AISLE</div></header>
<main>
<div class="code" aria-label="Error {code}">{code}</div>
<div class="hero"><div><h1>{headline}</h1><p class="sub">{sub}</p>
<div class="candy" aria-hidden="true">{candy}</div></div>
<button class="burst" type="button"><span class="big">{burst_big}</span><p>{burst_small}</p><p class="tap">Tap the starburst. Everybody does.</p></button></div>
<div class="talker">{talker}</div>
<section class="shelf">{cards_html}</section>
<a class="cta" href="../index.html">← Back to the magazine rack</a>
</main>
<footer>{fine}<br>THE SEV is a parody convenience store of the imagination. Any resemblance to actual Slurpees is delicious and entirely intentional as homage; no logos were harmed or reproduced. Prices in imaginary dollars. Matt Damon not actually starring, but wouldn't that be something.</footer>
<div class="stripes"></div><script>{JS}</script></body></html>"""

ADS = [
 # flagship 404
 ("404","Page Not Found, But Snacks Found","This page wandered off. The snacks stayed.",
  "You came looking for a page and found a convenience store instead. That's not an error, that's an upgrade. Grab a Slurpee, flip the basketball mag, consider the Danish. Just a Slurpee is enough — it always was.",
  "2 FOR $5","Snowballs &amp; candy buttons, mix &amp; match, forever",
  [("The Basketball Mag","Glossy. Loud. Somebody on the cover is mid-dunk and mid-shout. You don't need it. You're going to read it standing up anyway.","$6.99"),
   ("The Danish, Sir?","Flaky, glazed, structurally unsound in the best way. The clerk asks every time. The answer is sometimes yes.","$2.49"),
   ("Wonder Enriched Bread","Enriched with wonder. Builds strong pages twelve ways. The dots alone are worth the trip.","$3.19")],
  "SHELF TALKER: Lost? You're not lost. You're in the error aisle. Everything here is on sale.",
  "404 = page not found. Snack found. Net win."),
 # 443 x8
 ("443-1","Secure Connection, Insecure Snacking","Your connection is encrypted. Your cravings are not.",
  "443 is the secure port — padlock on the door, fluorescent lights humming. Inside: Wheaties with Mr. T energy, pitying the fool who skips breakfast. This page is locked down tight and fully stocked.",
  "PADLOCK PRICES","Locked in. No take-backs. Mr. T approved* (*not really)",
  [("Wheaties, Champion Size","The breakfast of champions and of people who clicked a secure link at 2 a.m. Both are athletes.","$5.49"),
   ("Candy Buttons","Dots on paper. You eat the paper a little. Everyone does. It's part of the format.","$1.29"),
   ("Target Snowballs","Coconut, marshmallow, pink or white. A snowball you can eat in July. Science weeps with joy.","$1.99")],
  "SHELF TALKER: HTTPS stands for Hot Tamales, Twice the Sugar.",
  "443 = the secure port. The only thing leaking here is the Slurpee machine, slightly."),
 ("443-2","The 76ers Edition","Trust the process. Trust the snack aisle.",
  "Philadelphia energy: red, white, blue, and a bell that rings when you buy two of anything. This secure page has been rebuilding for years and tonight it finally makes the playoffs of error pages.",
  "RING THE BELL","Buy two, ring once. House rules.",
  [("Soft Pretzel, Stadium Grade","Salt like gravel, mustard like a decision. Eat it in the stands of your own browser.","$3.75"),
   ("76ers Foam Finger","Point at the error. Point at the deal. The finger points both ways, spiritually.","$9.99"),
   ("Cheesesteak, Whiz Wit","Ordered correctly or not at all. The secure connection respects your choices.","$11.50")],
  "SHELF TALKER: This page has home-court advantage and a full magazine rack.",
  "443, but make it Philadelphia. No pages were tanked in the making of this ad."),
 ("443-3","Matt Damon Starring","Now showing: The Page That Wasn't There.",
  "Kodiak films presents a gripping drama: a man, a secure connection, a Slurpee going slowly flat. Matt Damon starring* as The Customer. 'You want this basketball mag?' 'Yeah, no, I'm good.' Cinema.",
  "NOW SHOWING","One screen. No refunds. Extra butter on the error.",
  [("Movie Poster, Slightly Crooked","Hung by the door since 2009. Nobody remembers the movie. Everybody remembers the poster.","FREE TO LOOK"),
   ("Popcorn, Gas-Station Cut","Popped sometime this fiscal quarter. Still counts. Still great.","$2.99"),
   ("The Sequel Nobody Asked For","443-3: The Return. Coming soon to a secure port near you.","$99.99")],
  "SHELF TALKER: Two thumbs up. Both thumbs are holding Slurpees.",
  "*Matt Damon is not starring. But the energy is Damon-adjacent and we stand by it."),
 ("443-4","Magazine Rack Manifesto","Hustler, Playboy, and the basketball mag walk into a store.",
  "Behind the counter, behind the scenes, the whole rack hums: glossy covers, loud headlines, a Danish sweating gently in its wrapper. This secure page keeps the good stuff up high and the deals down low.",
  "TOP SHELF","You have to ask. The asking is part of it.",
  [("The Basketball Mag, Again","It's still there. It's always there. Issue 443, collector's edition.","$6.99"),
   ("Behind-The-Scenes Pass","See how the error is made. It's mostly fluorescent light and confidence.","$4.43"),
   ("The Danish, Revisited","Sir. The Danish. It's been asking about you.","$2.49")],
  "SHELF TALKER: Read it here, buy it here, pretend you didn't read it here.",
  "443: the secure port with the best-lit magazine rack on the internet."),
 ("443-5","Slurpee Weather Report","Brain freeze warning in effect for this secure page.",
  "Forecast: 100% chance of cherry, blue raspberry moving in by evening. The machine churns like a tiny glacier with a marketing department. Just a Slurpee is enough. It says so right on the cup of life.",
  "FREE REFILLS*","*Refills of confidence. Slurpee refills cost money.",
  [("Cherry, Classic","Red as the stripes over the door. Tastes like summer and a warning label.","$1.89"),
   ("Blue Raspberry","A flavor that does not exist in nature and does not care. Icon behavior.","$1.89"),
   ("The Swirl","Half cherry, half blue, fully a decision you made with your whole chest.","$1.89")],
  "SHELF TALKER: Brain freeze is just your head applauding.",
  "443 served at exactly 28 degrees, like all great secure connections."),
 ("443-6","Wonder Bread Economics","Enriched pages, twelve ways strong.",
  "This secure page is built like Wonder bread: soft, dotted, impossible to be mad at. Economists call it the loaf standard. Kids call it lunch. The Sev calls it aisle three, end cap, can't miss it.",
  "12 WAYS","Strong pages. Strong sandwiches. Strong error handling.",
  [("The Dots","Red, yellow, blue — the original interface. No update required since forever.","INCLUDED"),
   ("Crust, Optional","Cut it off, keep it on. The secure connection does not judge.","$0.00"),
   ("PB&amp;J, Pre-Made","For the traveler who has seen things. Sealed like this very port.","$2.79")],
  "SHELF TALKER: Wonder is an ingredient. Check the label. It's right there.",
  "443: enriched with wonder, fortified with jokes."),
 ("443-7","Candy Button Classics","The dot-matrix original, still in print.",
  "Before pixels, there were candy buttons: a grid of sugar dots on paper, each one a tiny decision. This secure page runs on the same technology — small, sweet, slightly stuck to the backing.",
  "EAT THE GRID","Paper included. Paper is part of it. We checked.",
  [("Strip of Buttons","Twenty dots, zero regrets, one (1) paper fiber. A classic for a reason.","$1.29"),
   ("Wax Bottles","Bite, sip, chew the bottle. A beverage and a toy and a dare.","$0.99"),
   ("Candy Necklace","Wearable inventory. Fashion that depreciates deliciously.","$1.49")],
  "SHELF TALKER: Retro is just candy that never left.",
  "443 dots connected securely. Some dots were eaten. That's the system working."),
 ("443-8","Open All Night","The secure port never sleeps. Neither does the clerk.",
  "3 a.m. energy: one car in the lot, one song on the radio, one page that refuses to load but offers you a hot dog instead. The Sev at night is a lighthouse for the hungry and the lost.",
  "24 HOURS","Errors at noon. Errors at midnight. Same great prices.",
  [("Roller Grill Hot Dog","It's been rolling since the Clinton administration of this page. Still rolling. Still $1.99 in our hearts.","$1.99"),
   ("Coffee, Trucker Strength","Brewed strong enough to secure your connection manually.","$1.49"),
   ("The Clerk's Playlist","All killer, no filler, one (1) saxophone solo per hour by law.","FREE")],
  "SHELF TALKER: If the lights are on, the deals are on. The lights are always on.",
  "443 after dark: same port, better stories."),
 # 505
 ("505","HTTP Version Not Supported, Jeans Version Very Supported","Your browser speaks a dialect we don't stock.",
  "505 means the server doesn't support the HTTP version you asked for. But you know what version we do support? The 505 — the regular-fit classic, straight leg, sits at the waist, goes with everything including this error.",
  "505","The fit that fits. Since forever. In denim we trust.",
  [("505 Regular Fit","Straight through the leg, honest through the error. No skinny, no drama.","$59.50"),
   ("HTTP/0.9, Vintage","The original protocol, like raw denim: stiff, pure, breaks in beautifully.","PRICELESS"),
   ("Upgrade Your Browser","Or don't. The jeans work either way. That's the beauty of the 505.","FREE")],
  "SHELF TALKER: Version not supported? Try the version with five pockets.",
  "505: HTTP version not supported. Denim version extremely supported."),
 # 507
 ("507","Insufficient Storage, Sufficient Denim","The server is full. The jeans have room.",
  "507 means insufficient storage — the server can't fit your request. Straight-up Levi's logic: 501 begat 505, 505 begat 507, and the 507 carries everything you own in five pockets and a coin pocket for luck. Storage problem solved, fashionably.",
  "507","More room. More pockets. More you.",
  [("501, The Original","Button fly, big energy, the grandfather of every error page in denim.","$69.50"),
   ("505, The Classic","Zip fly, straight leg, the middle child who holds the family together.","$59.50"),
   ("507, The Roomy One","Extra storage for extra life. Your request fits now. You're welcome.","$64.50")],
  "SHELF TALKER: Server full? Jeans aren't. Five pockets of pure capacity.",
  "507: insufficient storage on the server, abundant storage in the denim."),
]

written = []
for code, title, head, sub, bb, bs, cards, talker, fine in ADS:
    cls = "denim" if code in ("505", "507") else ""
    fname = f"{code}.html"
    with open(os.path.join(PAGES, fname), "w") as f:
        f.write(page(code.split("-")[0], title, head, sub, bb, bs, cards, talker, fine, cls))
    written.append((fname, code, title))

links = "".join(f'<a class="card" style="text-decoration:none;color:inherit;display:block" href="pages/{fn}"><h2>{code}</h2><p>{t}</p><span class="price">OPEN →</span></a>' for fn, code, t in written)
index = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>THE SEV — Error Aisle · 404 / 443 / 505 / 507</title><style>{CSS}</style></head>
<body><div class="stripes"></div>
<header><div class="logo">THE <b>SEV</b> <i>R-P-E-E</i></div><div class="open">OPEN 24 HOURS · ERROR AISLE</div></header>
<main><div class="code">ERR</div>
<h1>We're just making ads now. Boom.</h1>
<p class="sub">The full Sev error family: one flagship 404, eight secure 443s, a 505 and a 507 in straight-up denim. Slurpee weather, candy buttons, snowballs, Wonder bread, magazine-rack energy. Just a Slurpee is enough.</p>
<div class="talker">SHELF TALKER: Every error page is an ad now. That's the whole business model.</div>
<section class="shelf">{links}</section></main>
<footer>Staged for Sven's eye, 2026-12-18. Parody homage throughout — drawn in CSS, no brand logos reproduced. Count that started it: zero pre-existing 404 joke pages in the toolkits, so the 443s doubled the floor of eight.</footer>
<div class="stripes"></div></body></html>"""
with open(os.path.join(ROOT, "index.html"), "w") as f:
    f.write(index)
print("wrote", len(written), "pages + index")
for w in written: print(w)

# --- single-file go-live bundle (sev-443-go-live-v0.1.html) ---
# Each page is embedded as an iframe srcdoc. The standalone pages link
# "../index.html" (the magazine rack); inside the bundle that path does not
# exist, so bundle copies only swap the rack link for a postMessage to the
# parent shell, which shows the flagship 404 and scrolls back to the rack nav.
import json
RACK_STANDALONE = '<a class="cta" href="../index.html">← Back to the magazine rack</a>'
RACK_BUNDLE = ('<a class="cta" href="#" '
               'onclick="parent.postMessage(\'sev-rack\',\'*\');return false;">'
               '← Back to the magazine rack</a>')
labels, titles, frames = [], [], []
for i, ((fname, code, title), ad) in enumerate(zip(written, ADS)):
    with open(os.path.join(PAGES, fname)) as f:
        doc = f.read()
    assert doc.count(RACK_STANDALONE) == 1, fname
    doc = doc.replace(RACK_STANDALONE, RACK_BUNDLE)
    assert "../index.html" not in doc, fname
    labels.append(code.replace("-", "·"))
    titles.append(f"{code.split('-')[0]} — {title} · THE SEV")
    hidden = "" if i == 1 else " hidden"  # default view: 443·1
    frames.append(f'<iframe title="{html.escape(titles[-1], quote=True)}" data-i="{i}"{hidden} '
                  f'srcdoc="{html.escape(doc, quote=True)}"></iframe>')
nav = "".join(f'<button data-i="{i}" aria-pressed="{"true" if i == 1 else "false"}">{lab}</button>'
              for i, lab in enumerate(labels))
bundle = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>THE SEV — 443 Go-Live Edition</title><style>
*{{box-sizing:border-box}}body{{margin:0;background:#20242b;color:#fff6e3;font-family:Arial,Helvetica,sans-serif}}
.stripes{{height:26px;background:linear-gradient(180deg,#f26522 0 33%,#e1251b 33% 66%,#007a3d 66%)}}
header{{padding:14px 16px 8px;display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:end}}
h1{{font-family:"Arial Black",Arial,sans-serif;margin:0;font-size:clamp(26px,6vw,44px)}}h1 b{{color:#e1251b}}h1 i{{color:#39d98a;font-style:normal}}
p{{margin:4px 0 0;color:#ffc72c;font-weight:bold}}nav{{display:flex;gap:8px;flex-wrap:wrap;padding:8px 16px 14px}}
button{{min-height:48px;min-width:56px;border:3px solid #fff6e3;background:#fff6e3;color:#20242b;font-weight:900;border-radius:999px;padding:10px 14px;cursor:pointer}}
button[aria-pressed="true"]{{background:#ffc72c;border-color:#ffc72c;box-shadow:4px 4px 0 #e1251b}}
iframe{{display:block;width:100%;height:calc(100dvh - 190px);min-height:560px;border:0;background:#fff6e3}}iframe[hidden]{{display:none}}
footer{{padding:10px 16px 18px;font-size:13px;color:#ddd}}@media(max-width:640px){{iframe{{height:calc(100dvh - 250px)}}}}
</style></head><body><div class="stripes"></div><header><div><h1>THE <b>SEV</b> <i>443</i></h1><p>We're just making ads now. Boom.</p></div><strong id="now"></strong></header>
<nav aria-label="Error aisle">{nav}</nav>{''.join(frames)}<footer>Single-file go-live edition · flagship 404, eight 443s, 505 and 507 · staged, not yet published · homage colours/layout only, no logos.</footer>
<script>const T={json.dumps(titles)};const b=[...document.querySelectorAll('button')],f=[...document.querySelectorAll('iframe')],n=document.getElementById('now');
function show(i){{b.forEach((x,j)=>x.setAttribute('aria-pressed',j===i));f.forEach((x,j)=>x.hidden=j!==i);n.textContent=T[i];history.replaceState(null,'','#'+b[i].textContent.replace('·','-'));}}
addEventListener('message',e=>{{if(e.data==='sev-rack'){{show(0);scrollTo({{top:0,behavior:'smooth'}});}}}});
b.forEach((x,i)=>x.onclick=()=>show(i));const h=location.hash.slice(1);const k=b.findIndex(x=>x.textContent.replace('·','-')===h);show(k>=0?k:1);</script></body></html>"""
assert "../index.html" not in bundle
with open(os.path.join(ROOT, "sev-443-go-live-v0.1.html"), "w") as f:
    f.write(bundle)
print("wrote bundle", len(bundle.encode()), "bytes")
