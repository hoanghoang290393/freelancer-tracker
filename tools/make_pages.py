"""Generate the SEO guide pages + sitemap for the FBT sales site.
BASE is the only place the public address lives (change it when the site moves domain)."""
import os, sys, html, json

BASE = os.environ.get("BASE", "https://freelancer.macappkit.com/")
BUY = "https://buy.polar.sh/polar_cl_BSb5h1oUbz1KeYysnG76NEbYQcQOUXfcC4kCq3hPoz3"
DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "fbt", "tools"))
from fbt.data import US_CATS, UK_CATS  # same category map the workbook ships with

PAY = "https://macappkit.gumroad.com/l/freelancer-tracker-2027"
NAME = "Freelancer Business Tracker 2027"

CSS = """:root{--g9:#052e22;--g8:#0b4a37;--g7:#0f6a4c;--g1:#e8f3ec;--g0:#f4faf6;--lime:#c8f43a;--lime2:#dcff6e;--ink:#0d1a14;--mute:#52635a;--line:#d5e3da;--warn:#b4411f}
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{margin:0;background:#fff;color:var(--ink);font:17px/1.6 "Avenir Next","Segoe UI",system-ui,-apple-system,Roboto,Helvetica,Arial,sans-serif}
.mono,.num,code,.kick,th,.stat b,.price b{font-family:ui-monospace,"SF Mono",SFMono-Regular,Menlo,Consolas,monospace;font-variant-numeric:tabular-nums}
.w{max-width:1120px;margin:0 auto;padding:0 20px}
a{color:var(--g7)}
header.top{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.94);border-bottom:1px solid var(--line);backdrop-filter:blur(8px)}
header.top .w{display:flex;align-items:center;justify-content:space-between;gap:12px;height:60px}
.logo{display:flex;align-items:center;gap:10px;font-weight:800;color:var(--g9);text-decoration:none;letter-spacing:-.01em;font-size:16px}
.logo i{width:28px;height:28px;background:var(--g9);border-radius:5px;display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:2px;padding:5px}
.logo i:before,.logo i:after{content:"";background:var(--lime);border-radius:1px}.logo i:after{background:#fff;opacity:.85;grid-column:2;grid-row:2}
.navl{display:none;gap:22px;font-size:14px;font-weight:600}.navl a{color:var(--mute);text-decoration:none}.navl a:hover{color:var(--g9)}
.btn{display:inline-block;background:var(--lime);color:var(--g9)!important;font-weight:800;text-decoration:none;padding:14px 24px;border-radius:6px;border:2px solid var(--g9);box-shadow:4px 4px 0 var(--g9);transition:transform .08s,box-shadow .08s;font-size:16px;line-height:1.2}
.btn:hover,.btn:focus-visible{transform:translate(2px,2px);box-shadow:2px 2px 0 var(--g9)}
.btn.sm{padding:9px 16px;font-size:14px;box-shadow:3px 3px 0 var(--g9)}
.btn2{display:inline-block;background:#fff;color:var(--g9)!important;font-weight:700;text-decoration:none;padding:14px 22px;border-radius:6px;border:2px solid var(--g9);font-size:16px;line-height:1.2}
.btn2:hover,.btn2:focus-visible{background:var(--g1)}
.hero{position:relative;overflow:hidden;background:var(--g0);border-bottom:1px solid var(--line)}
.hero:before{content:"";position:absolute;inset:0;background-image:linear-gradient(var(--line) 1px,transparent 1px),linear-gradient(90deg,var(--line) 1px,transparent 1px);background-size:64px 32px;opacity:.7;mask-image:linear-gradient(180deg,#000 40%,transparent);-webkit-mask-image:linear-gradient(180deg,#000 40%,transparent)}
.hero .w{position:relative;display:grid;gap:36px;padding-top:44px;padding-bottom:56px}
.cell{position:absolute;background:var(--lime);opacity:.55;width:64px;height:32px}
.kick{display:inline-block;background:var(--g9);color:var(--lime);font-size:12px;font-weight:700;letter-spacing:.08em;padding:6px 10px;border-radius:3px;text-transform:uppercase}
h1{font-size:clamp(34px,6.4vw,64px);line-height:1.04;letter-spacing:-.035em;font-weight:900;color:var(--g9);margin:.4em 0 .35em}
h1 em{font-style:normal;background:var(--lime);padding:0 .12em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
h2{font-size:clamp(26px,4vw,40px);line-height:1.1;letter-spacing:-.03em;font-weight:900;color:var(--g9);margin:0 0 .4em}
h3{font-size:18px;line-height:1.3;margin:0 0 .3em;color:var(--g9)}
.lead{font-size:clamp(18px,2.2vw,21px);color:#26352d;max-width:40em}
.cta-row{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin:26px 0 12px}
.small{font-size:14px;color:var(--mute)}
.win{background:#fff;border:2px solid var(--g9);border-radius:10px;box-shadow:8px 8px 0 var(--g9);overflow:hidden}
.win .bar{display:flex;align-items:center;gap:7px;background:var(--g9);padding:9px 12px}
.win .bar i{width:11px;height:11px;border-radius:50%;background:#3d7a62}.win .bar i:first-child{background:var(--lime)}
.win .bar span{margin-left:8px;color:#bcd9cb;font:12px ui-monospace,Menlo,monospace;overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.win img{display:block;width:100%;height:auto;border:0}
.stats{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));border-bottom:1px solid var(--line)}
.stat{padding:22px 16px;border-right:1px solid var(--line);border-bottom:1px solid var(--line)}
.stat:nth-child(2n){border-right:0}.stat b{display:block;font-size:clamp(26px,5vw,38px);color:var(--g9);letter-spacing:-.04em;line-height:1}
.stat span{display:block;font-size:13px;color:var(--mute);margin-top:6px}
section.s{padding:64px 0 8px}
.feat{display:grid;gap:18px;grid-template-columns:minmax(0,1fr);margin-top:28px}
.f{border:1px solid var(--line);border-radius:8px;padding:20px;background:#fff;position:relative}
.f svg{width:44px;height:44px;margin-bottom:12px;display:block}
.f p{margin:0;font-size:15.5px;color:#33443b}
.shots{display:grid;gap:26px;margin-top:28px;grid-template-columns:minmax(0,1fr)}
.shots figcaption{font-size:13px;color:var(--mute);margin-top:10px;font-family:ui-monospace,Menlo,monospace}
.shots figure{margin:0}
.cmp{overflow-x:auto;margin-top:24px;border:2px solid var(--g9);border-radius:8px}
table{border-collapse:collapse;width:100%;font-size:15px;background:#fff}
th,td{padding:12px 14px;text-align:left;border-bottom:1px solid var(--line);vertical-align:top}
th{background:var(--g9);color:#fff;font-size:12px;letter-spacing:.06em;text-transform:uppercase;white-space:nowrap}
tr:last-child td{border-bottom:0}td:first-child{font-weight:700;color:var(--g9)}
.cmp table{min-width:560px}.cmp td:last-child{background:var(--g0)}.cmp th:last-child{background:var(--g7)}
.split{display:grid;gap:26px;margin-top:24px;grid-template-columns:minmax(0,1fr)}
.box{border:1px solid var(--line);border-radius:8px;padding:20px 22px;background:#fff}
.box ul{margin:.4em 0 0;padding-left:1.1em}.box li{margin:.3em 0}
.box.no{background:#fff6f2;border-color:#f0cdbf}.box.no h3{color:var(--warn)}
.chk{list-style:none;padding:0!important;margin:.5em 0 0}.chk li{position:relative;padding-left:28px}
.chk li:before{content:"";position:absolute;left:0;top:.35em;width:16px;height:16px;border-radius:3px;background:var(--lime);border:2px solid var(--g9)}
.chk li:after{content:"";position:absolute;left:5px;top:.5em;width:6px;height:3px;border-left:2px solid var(--g9);border-bottom:2px solid var(--g9);transform:rotate(-45deg)}
details{border-bottom:1px solid var(--line);padding:2px 0}details:first-of-type{border-top:1px solid var(--line)}
summary{cursor:pointer;font-weight:700;color:var(--g9);padding:15px 36px 15px 0;list-style:none;position:relative}
summary::-webkit-details-marker{display:none}
summary:after{content:"+";position:absolute;right:4px;top:11px;font:700 24px ui-monospace,Menlo,monospace;color:var(--g7)}
details[open] summary:after{content:"\\2212"}
details p{margin:0 0 16px;color:#33443b;max-width:46em}
.price{background:var(--g9);color:#fff;border-radius:12px;padding:30px 24px;margin:34px 0 0;display:grid;gap:22px;grid-template-columns:minmax(0,1fr);position:relative;overflow:hidden}
.price:before{content:"";position:absolute;right:-40px;top:-40px;width:200px;height:200px;background:var(--lime);opacity:.14;transform:rotate(12deg)}
.price b{display:block;font-size:clamp(56px,12vw,92px);color:var(--lime);letter-spacing:-.06em;line-height:.9}
.price .pn{color:#bcd9cb;font-size:14px;margin-top:8px}
.price ul{margin:0;padding:0;list-style:none;position:relative}.price li{padding:6px 0 6px 26px;position:relative;font-size:16px}
.price li:before{content:"";position:absolute;left:0;top:13px;width:10px;height:10px;background:var(--lime)}
.price .btn{box-shadow:4px 4px 0 var(--lime);border-color:var(--lime)}
.price .btn2{background:transparent;color:#fff!important;border-color:#fff}.price .btn2:hover{background:rgba(255,255,255,.12)}
.price .small{color:#a3c4b5}
footer{margin-top:72px;background:var(--g9);color:#bcd9cb;padding:30px 0 40px;font-size:14px}
footer a{color:var(--lime)}footer p{margin:.4em 0}
.article{max-width:780px;margin:0 auto;padding:40px 20px 0}
.article h1{font-size:clamp(30px,5.4vw,46px)}
.prose h2{font-size:clamp(23px,3.4vw,30px);margin:1.8em 0 .5em}
.prose h3{font-size:18px;margin:1.3em 0 .2em}
.prose img{width:100%;height:auto;border:2px solid var(--g9);border-radius:10px;box-shadow:6px 6px 0 var(--g9);margin:22px 0}
.prose table{margin:1em 0}.prose .tw{overflow-x:auto;border:2px solid var(--g9);border-radius:8px}.prose .tw table{min-width:520px;margin:0}
.crumb{font:600 13px ui-monospace,Menlo,monospace;color:var(--mute)}.crumb a{color:var(--mute)}
.card.cta{margin:48px 0 0}
main{overflow-wrap:anywhere}
@media(min-width:720px){
 .navl{display:flex}.stats{grid-template-columns:repeat(4,minmax(0,1fr))}.stat{border-bottom:0}.stat:nth-child(2n){border-right:1px solid var(--line)}.stat:last-child{border-right:0}
 .feat{grid-template-columns:repeat(3,minmax(0,1fr))}.shots{grid-template-columns:repeat(2,minmax(0,1fr))}.split{grid-template-columns:repeat(2,minmax(0,1fr))}
 .price{grid-template-columns:1fr 1fr;padding:40px;align-items:center}
}
@media(min-width:960px){.hero .w{grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);align-items:center;padding-top:64px;padding-bottom:76px}}
td:first-child{overflow-wrap:normal;word-break:normal}
@media(max-width:719px){th{white-space:normal;overflow-wrap:normal;word-break:normal;font-size:10.5px;letter-spacing:.02em}.cmp table{min-width:0}td{padding:10px 9px;font-size:14px}th{padding:10px 9px}td:first-child{min-width:96px}}
"""

LOGO = '<a class="logo" href="./"><i></i>Freelancer Tracker</a>'
PRICE = f"""<div class="price"><div><b>$12</b><div class="pn">one-time &middot; Excel .xlsx &middot; US + UK in one ZIP</div></div>
<div><ul><li>US and UK workbooks, blank and with sample data</li><li>START HERE guide (PDF, US Letter and A4)</li><li>No subscription, no account, your data stays in your file</li></ul>
<p style="margin:22px 0 10px"><a class="btn" href="{BUY}">Buy now &ndash; $12</a> <a class="btn2" href="{PAY}" style="margin-left:6px">Pay with PayPal</a></p>
<p class="small">Digital download &ndash; nothing is shipped. Polar emails a link right after purchase. Refunds within 14 days: reply to your Polar receipt.</p></div></div>"""

CTA = f"""<div class="price"><div><b>$12</b><div class="pn">one-time &middot; Excel workbook</div></div>
<div><p style="margin:0 0 14px;color:#e5f1ea">Freelancer Business Tracker 2027: Excel workbook for US (Schedule C) and UK (SA103) self-employed people &ndash; invoices, time log, expenses, mileage, monthly totals and a tax set-aside estimate. Built and tested in desktop Excel (Windows and Mac).</p>
<p style="margin:0"><a class="btn" href="{BUY}">Buy now &ndash; $12</a> <a class="btn2" href="{PAY}" style="margin-left:6px">Pay with PayPal</a></p><p class="small" style="margin-top:12px"><a href="./" style="color:#c8f43a">See every tab</a></p></div></div>"""

NOTE = """<p class="small"><b>Not tax advice.</b> This page and the spreadsheet help you keep records and plan. They do not calculate your tax bill. Check the IRS or HMRC rules, or ask a tax professional.</p>"""

HEAD_NAV = f"""<header class="top"><div class="w">{LOGO}<nav class="navl"><a href="./#features">Features</a><a href="./#compare">Compare</a><a href="./#faq">FAQ</a><a href="privacy.html">Privacy</a></nav><a class="btn sm" href="{BUY}">Buy $12</a></div></header>"""
THANKS = """<script>if(new URLSearchParams(location.search).get("thanks")){var b=document.createElement("div");b.setAttribute("role","status");b.style.cssText="position:sticky;top:0;z-index:30;background:#0b4a37;color:#fff;padding:14px 18px;font:600 16px/1.4 system-ui,sans-serif;text-align:center";b.textContent="Thank you! Your download link is in the Polar receipt email (check spam too). Open START-HERE first.";document.body.prepend(b)}</script>"""


def footer_html():
    g = "".join(f'<a href="{s}">{html.escape(t.split(":")[0].split(" – ")[0])}</a> &middot; ' for s, t in GUIDES)
    return f"""<footer><div class="w"><p>Guides: <a href="quickbooks-self-employed-alternative.html">QuickBooks Self-Employed alternative</a> &middot; <a href="schedule-c-spreadsheet.html">Schedule C spreadsheet</a> &middot; <a href="sa103-spreadsheet.html">UK SA103 spreadsheet</a> &middot; <a href="mileage-log-spreadsheet.html">Mileage log spreadsheet</a></p>
<p>More spreadsheet templates: <a href="https://sheets.macappkit.com/">project, rental property, wedding and trip planners</a>.</p>
<p>{NAME} &middot; <a href="privacy.html">Privacy</a> &middot; Not tax advice. Not Making Tax Digital software. Payments are handled by Polar as merchant of record. Made with AI help (Claude).</p></div></footer>"""


def head(title, desc, url, typ="article", extra=""):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}"><link rel="icon" href="favicon.ico" sizes="any">
<link rel="stylesheet" href="style.css">
<meta property="og:type" content="{typ}"><meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/og.jpg"><meta name="twitter:card" content="summary_large_image">
{extra}</head><body>
"""


def wrap_tables(body):
    import re
    return re.sub(r"(<table>.*?</table>)", r'<div class="tw">\1</div>', body, flags=re.S)


def page(slug, title, desc, h1, body, faq=()):
    url = BASE + slug
    ld_faq = ""
    body = wrap_tables(body)
    if faq:
        items = ",".join('{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}'
                         % (json_str(q), json_str(a)) for q, a in faq)
        ld_faq = f'<script type="application/ld+json">{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{items}]}}</script>'
        body += "<h2>Questions</h2>" + "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in faq)
    out = head(title, desc, url, "article", ld_faq) + HEAD_NAV + f"""
<main class="article">
<p class="crumb"><a href="./">Home</a> / guide</p>
<h1>{h1}</h1>
<div class="prose">
{body}
</div>
{CTA}
<div style="margin-top:22px">{NOTE}</div>
<h2 style="margin-top:1.6em;font-size:24px">More guides</h2>
<ul>{''.join(f'<li><a href="{s}">{html.escape(t)}</a></li>' for s, t in GUIDES if s != slug)}</ul>
</main>
{footer_html()}
</body></html>
"""
    open(os.path.join(DOCS, slug), "w").write(out)


def json_str(s):
    import json
    return json.dumps(s)


GUIDES = [
    ("quickbooks-self-employed-alternative.html", "QuickBooks Self-Employed alternative: a one-time spreadsheet"),
    ("schedule-c-spreadsheet.html", "Schedule C expense categories spreadsheet (every line)"),
    ("sa103-spreadsheet.html", "UK sole trader spreadsheet by SA103 box"),
    ("mileage-log-spreadsheet.html", "Mileage log spreadsheet for IRS and HMRC rates"),
]


def us_table():
    rows = "".join(f"<tr><td>{html.escape(n)}</td><td>{l}</td><td>{'Settings meals % (50% by default)' if f == 'meals' else ('not counted' if f == '0' else 'full amount')}</td></tr>"
                   for n, l, f in US_CATS)
    return f"<table><tr><th>Category in the workbook</th><th>Schedule C</th><th>Counted as</th></tr>{rows}</table>"


def uk_table():
    rows = "".join(f"<tr><td>{html.escape(n)}</td><td>{s}</td><td>{fbox}</td></tr>" for n, s, fbox, _ in UK_CATS)
    return f"<table><tr><th>Category in the workbook</th><th>SA103S (short)</th><th>SA103F (full)</th></tr>{rows}</table>"


def ic(path):
    return f'<svg viewBox="0 0 44 44" fill="none" stroke="#052e22" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="3" width="38" height="38" rx="7" fill="#e8f3ec"/>{path}</svg>'


ICONS = {
    "inv": ic('<rect x="13" y="9" width="18" height="26" rx="2" fill="#fff"/><path d="M17 16h10M17 21h10M17 26h5"/><path d="M26 30l2 2 4-4" stroke="#0f6a4c"/><rect x="3" y="3" width="10" height="6" fill="#c8f43a" stroke="none"/>'),
    "time": ic('<circle cx="22" cy="23" r="12" fill="#fff"/><path d="M22 16v7l5 3"/><path d="M18 8h8" /><rect x="3" y="3" width="10" height="6" fill="#c8f43a" stroke="none"/>'),
    "exp": ic('<path d="M10 12h24l-2 20H12z" fill="#fff"/><path d="M16 12V9h12v3"/><path d="M17 20h10M17 26h7"/><rect x="3" y="3" width="10" height="6" fill="#c8f43a" stroke="none"/>'),
    "mile": ic('<path d="M8 30c6-2 6-10 12-10s6 8 16 4" /><circle cx="10" cy="30" r="3" fill="#c8f43a"/><path d="M34 12v8" /><path d="M30 16l4-4 4 4" /><rect x="3" y="3" width="10" height="6" fill="#c8f43a" stroke="none"/>'),
    "sum": ic('<path d="M10 33V22M18 33V14M26 33V19M34 33V10" stroke-width="4"/><path d="M8 34h28"/><rect x="3" y="3" width="10" height="6" fill="#c8f43a" stroke="none"/>'),
    "chk": ic('<rect x="9" y="11" width="26" height="22" rx="3" fill="#fff"/><path d="M15 20l3 3 6-7" stroke="#0f6a4c"/><path d="M28 21h4M15 28h17"/><rect x="3" y="3" width="10" height="6" fill="#c8f43a" stroke="none"/>'),
}

HOME_FAQ = [
    ("How do I get the file?", "Polar emails you a download link right after purchase. Download the ZIP on a computer, unzip it and open START-HERE."),
    ("Does it work in Google Sheets?", "It was built and tested in Microsoft Excel. It uses only functions Google Sheets supports, but it has not been tested there, so Excel is the safe choice."),
    ("Does it work on Mac?", "It is a standard .xlsx file with no macros. It was built and tested in Microsoft Excel; phone and tablet apps may not show charts or protection correctly."),
    ("Will it work for the tax year 2026 or 2026–27?", "Yes. The tax-year start date is one cell on the Settings tab. Defaults are 1 Jan 2027 (US) and 6 Apr 2027 (UK)."),
    ("Are the mileage rates for 2027?", "Not yet. 2027 rates had not been published when the file was made. It ships with the latest published rates (IRS 76¢ from 1 Jul 2026; HMRC 55p/25p, motorcycles 24p for 2026–27) and you update one cell."),
    ("Does it work out my tax?", "No. It is not tax advice and does not calculate your bill. It groups your income and expenses by Schedule C line or SA103 box and sets aside a percentage you choose."),
    ("Can I send my figures to HMRC with it?", "No. It is not Making Tax Digital software and cannot submit anything to HMRC."),
    ("What if I do not like it?", "Within 14 days, reply to your Polar receipt for a refund."),
]


def win(img, w, h, alt, title, lazy=True):
    l = ' loading="lazy"' if lazy else ""
    return f'<div class="win"><div class="bar"><i></i><i></i><i></i><span>{title}</span></div><img{l} src="img/{img}" width="{w}" height="{h}" alt="{alt}"></div>'


def home():
    title = "Freelancer Business Tracker Spreadsheet 2027 – Schedule C & UK Sole Trader (Excel)"
    desc = "Freelancer business tracker spreadsheet for Excel: invoices, time, self employed expense tracker, mileage log, tax set-aside. Schedule C (US) and HMRC SA103 (UK) sole trader spreadsheet. $12 one-time."
    ld = ('<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "Product", "name": NAME,
          "description": "Excel workbook (.xlsx) for freelancers and self-employed people: invoices, time log, expenses by IRS Schedule C line or HMRC SA103 box, mileage log, monthly summary and tax set-aside estimate. Digital download.",
          "image": BASE + "img/og.jpg", "url": BASE, "category": "Spreadsheet template",
          "offers": {"@type": "Offer", "price": "12.00", "priceCurrency": "USD", "availability": "https://schema.org/InStock", "url": BASE}}) + "</script>")
    ld += ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[' + ",".join(
        '{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}' % (json_str(q), json_str(a)) for q, a in HOME_FAQ) + "]}</script>")
    cells = "".join(f'<span class="cell" style="left:{x}px;top:{y}px"></span>' for x, y in [(128, 64), (192, 64), (704, 192), (768, 224), (1024, 96), (64, 288)])
    feats = [
        ("inv", "Invoices", "Due date from payment terms, part payments, balance, status (Paid, Open, Part paid, Overdue, Part paid – overdue, Credit note, or Check when the amount is missing) and days overdue."),
        ("time", "Time log", "Start/end times or hours, breaks, client or override rates, billable value, invoiced or not."),
        ("exp", "Self employed expense tracker", "Categories mapped to Schedule C lines (US) or SA103 boxes (UK). US business meals at 50% by default (editable)."),
        ("mile", "Mileage log spreadsheet", "Rate per mile is an input with the official source shown. Ships with the latest published rates: IRS 76¢ (from 1 Jul 2026); HMRC 55p for the first 10,000 miles, then 25p; motorcycles 24p (2026–27). 2027 rates were not published when this file was made – you update one cell."),
        ("sum", "Summaries", "Monthly Summary for each tax-year month, Tax Summary by line/box, and a Dashboard with 4 charts and a “Needs attention” list."),
        ("chk", "Mistakes explained", "A Check column on every entry tab says what to fix, for example: date not valid, client not on the Clients tab, Billable must be Yes or No."),
    ]
    fh = "".join(f'<div class="f">{ICONS[k]}<h3>{t}</h3><p>{d}</p></div>' for k, t, d in feats)
    shots = [("02-invoices.jpg", "Invoices tab with status and days overdue", "Invoices.xlsx – status + days overdue"),
             ("03-tax-summary-us-uk.jpg", "Tax Summary for US Schedule C and UK SA103", "Tax Summary – Schedule C / SA103"),
             ("04-mileage.jpg", "Mileage log tab", "Mileage – trips and rate"),
             ("05-monthly-summary.jpg", "Monthly Summary tab", "Monthly Summary"),
             ("06-time-clients.jpg", "Time log and Clients tabs", "Time Log + Clients"),
             ("07-start-here.jpg", "Start Here tab", "Start Here")]
    sh = "".join(f'<figure>{win(i, 1250, 1000, a, c)}<figcaption>{html.escape(c)}</figcaption></figure>' for i, a, c in shots)
    faq = "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in HOME_FAQ)
    body = f"""<section class="hero">{cells}<div class="w"><div>
<span class="kick">Excel spreadsheet &middot; US &amp; UK &middot; digital download</span>
<h1>The freelancer business tracker for your <em>2027</em> tax year</h1>
<p class="lead">One Excel workbook for the money side of freelancing: clients, invoices, other income, time, expenses, mileage, monthly totals and a tax set-aside estimate. Expenses are grouped by <b>IRS Schedule C line</b> (US) or <b>HMRC SA103 box</b> (UK sole trader).</p>
<div class="cta-row"><a class="btn" href="{BUY}">Buy now &ndash; $12 one-time</a> <a class="btn2" href="{PAY}">Pay with PayPal</a></div>
<p class="small">Pay once, no subscription. Polar emails your download link right after purchase.</p></div>
<div>{win("01-dashboard.jpg", 1250, 1000, "Dashboard tab of the Freelancer Business Tracker with four charts and a Needs attention list", "Freelancer-Tracker-US.xlsx – Dashboard", False)}</div></div></section>
<div class="w"><div class="stats"><div class="stat"><b>11</b><span>tabs, one workbook</span></div><div class="stat"><b>2,000</b><span>expense rows</span></div><div class="stat"><b>1,500</b><span>mileage trips</span></div><div class="stat"><b>$12</b><span>once, no subscription</span></div></div></div>

<div class="w"><section class="s"><h2>Who it is for</h2>
<div class="split"><div class="box"><ul class="chk"><li>Self-employed people and freelancers in the <b>US</b> (expenses by Schedule C line) or the <b>UK</b> (by SA103 box). Pick US or UK on the Settings tab.</li></ul></div>
<div class="box"><ul class="chk"><li>The tax year can start on any date. The files are set to 1 Jan 2027 (US) and 6 Apr 2027 (UK); change one cell to use them for 2026 or 2026&ndash;27.</li></ul></div></div></section>

<section class="s" id="features"><h2>What it does</h2><div class="feat">{fh}</div></section>

<section class="s"><h2>See the real file</h2><p class="small">Renders of the actual workbook.</p><div class="shots">{sh}</div></section>

<section class="s" id="compare"><h2>Spreadsheet vs. a subscription app</h2>
<p class="lead" style="font-size:17px">Intuit no longer offers QuickBooks Self-Employed to new customers and points them to QuickBooks Solopreneur, a monthly subscription. <a href="quickbooks-self-employed-alternative.html">Read the full comparison</a>.</p>
<div class="cmp"><table><tr><th></th><th>Subscription bookkeeping app</th><th>Freelancer Business Tracker</th></tr>
<tr><td>Price</td><td>Monthly fee</td><td class="num">$12 once</td></tr>
<tr><td>Bank feeds</td><td>Yes</td><td>No &ndash; you type or paste entries</td></tr>
<tr><td>Expenses by Schedule C line / SA103 box</td><td>Varies</td><td>Yes, built in</td></tr>
<tr><td>Invoices with status and days overdue</td><td>Varies</td><td>Yes</td></tr>
<tr><td>Mileage log</td><td>Often GPS</td><td>Typed trips at the IRS/HMRC rate</td></tr>
<tr><td>Your data</td><td>In their cloud</td><td>A file you own</td></tr></table></div>
<p class="small" style="margin-top:12px">If you have hundreds of card transactions a month and want them imported automatically, a subscription app is the better fit.</p></section>

<section class="s"><h2>What is in the download</h2>
<div class="split"><div class="box"><ul class="chk"><li>US Blank + UK Blank workbook (.xlsx)</li><li>US Sample + UK Sample workbook (.xlsx) with made-up example data</li><li>START HERE guide (PDF, US Letter and A4)</li><li>3 quick-guide images (PNG)</li></ul>
<p class="small" style="margin-top:14px"><b>11 tabs:</b> Start Here &middot; Settings &middot; Dashboard &middot; Invoices &middot; Other Income &middot; Clients &middot; Time Log &middot; Expenses &middot; Mileage &middot; Monthly Summary &middot; Tax Summary.</p>
<p class="small"><b>Room:</b> 150 clients &middot; 1,000 invoices &middot; 500 other income rows &middot; 2,000 time entries &middot; 2,000 expenses &middot; 1,500 trips.</p></div>
<div>{win("08-whats-included.jpg", 1250, 1000, "What is included in the download", "Download contents")}</div></div></section>

<section class="s"><h2>Built to not break</h2>
<div class="split"><div class="box"><ul class="chk"><li>Formula cells are locked (no password &ndash; you can unlock them); you type only in the yellow cells.</li><li>No macros, no add-ons. Uses only functions available in both Excel and Google Sheets.</li><li><b>Google Sheets:</b> built and tested in Microsoft Excel. Uses only functions Google Sheets supports.</li><li>Summary tabs (Dashboard, Monthly Summary, Tax Summary, Settings, Start Here) print one page wide on US Letter or A4. Logs print by selection.</li><li>Made with AI help; every formula and total was checked against an independent calculation (<span class="num">155,928</span> cells, 0 mismatches).</li></ul></div>
<div class="box no"><h3>Not included</h3><ul><li><b>Not tax advice.</b> It does not calculate your tax bill &ndash; the set-aside is a percentage you choose.</li><li><b>Not Making Tax Digital software</b> (it cannot submit anything to HMRC).</li><li>No VAT / sales tax, no payroll, no bank import, no invoice PDF generator, no currency conversion.</li><li>Needs a desktop spreadsheet app or a free Google account. Phone apps may not show charts or protection correctly.</li></ul></div></div></section>

<section class="s" id="buy"><h2>Get it</h2>{PRICE}</section>

<section class="s" id="faq"><h2>Questions</h2>{faq}</section></div>"""
    return head(title, desc, BASE, "product", ld) + HEAD_NAV + "<main>" + body + "</main>" + footer_html() + THANKS + "</body></html>\n"


def privacy():
    return head(f"Privacy – {NAME}", "Privacy policy: no cookies, no analytics, no third-party scripts.", BASE + "privacy.html") + HEAD_NAV + f"""<main class="article"><h1>Privacy</h1><div class="prose">
<p>This site is a static page. It sets no cookies, runs no analytics and loads no third-party scripts, fonts or trackers.</p>
<h2>Purchases</h2>
<p>When you click Buy you go to Polar, which acts as merchant of record. Polar handles payment, receipts, taxes on the sale and emailing your download link, under its own privacy policy. We do not receive your card details. The PayPal button goes to Gumroad, which handles that payment under its own policy.</p>
<h2>The spreadsheet</h2>
<p>The workbook is a local file. Whatever you type into it stays on your computer unless you choose to share it.</p>
<h2>Hosting</h2>
<p>The site is hosted on static hosting, which may keep standard server logs under the host's own policy.</p></div>
<p style="margin-top:24px"><a href="./">Back to the product page</a></p></main>{footer_html()}</body></html>
"""


def clean_urls():
    """Cloudflare serves /name for name.html and 307-redirects the .html form,
    so links, canonical, og:url and the sitemap all use the clean address."""
    import re
    for f in os.listdir(DOCS):
        if f.endswith((".html", ".xml")):
            p = os.path.join(DOCS, f)
            s = open(p).read()
            t = re.sub(r"(%s[a-z0-9-]+)\.html\b" % re.escape(BASE), r"\1", s)
            t = re.sub(r'(href="[a-z0-9-]+)\.html(?=[#"?])', r"\1", t)
            if t != s:
                open(p, "w").write(t)


def main():
    page(GUIDES[0][0],
         "QuickBooks Self-Employed Alternative – One-Time $12 Excel Spreadsheet (US & UK)",
         "QuickBooks Self-Employed is closed to new users. A one-time Excel alternative for freelancers: invoices, expenses by Schedule C line or SA103 box, mileage and tax set-aside. No subscription.",
         "A QuickBooks Self-Employed alternative you pay for once",
         f"""<p class="lead">Intuit no longer offers QuickBooks Self-Employed to new customers and points them to QuickBooks Solopreneur, a monthly subscription. If you mostly need to <b>log income, expenses and miles and know what to set aside for tax</b>, a spreadsheet does that job without a monthly bill.</p>
<h2>What a freelancer actually needs from the tool</h2>
<ul>
<li><b>Income</b> you were paid, by month, with unpaid invoices flagged.</li>
<li><b>Expenses grouped the way the tax form groups them</b> – Schedule C lines in the US, SA103 boxes in the UK – so year-end is copying totals, not sorting receipts.</li>
<li><b>Business miles</b> at the official rate.</li>
<li>A rough <b>tax set-aside</b> number so the bill is not a surprise.</li>
</ul>
<h2>Subscription app vs. this spreadsheet</h2>
<table><tr><th></th><th>Subscription bookkeeping app</th><th>Freelancer Business Tracker</th></tr>
<tr><td>Price</td><td>Monthly fee</td><td>$12 once</td></tr>
<tr><td>Bank feeds</td><td>Yes</td><td>No – you type or paste entries</td></tr>
<tr><td>Expenses by Schedule C line / SA103 box</td><td>Varies</td><td>Yes, built in</td></tr>
<tr><td>Invoices with status and days overdue</td><td>Varies</td><td>Yes</td></tr>
<tr><td>Mileage log</td><td>Often GPS</td><td>Typed trips at the IRS/HMRC rate</td></tr>
<tr><td>Your data</td><td>In their cloud</td><td>A file you own</td></tr>
</table>
<p>Be honest with yourself about bank feeds: if you have hundreds of card transactions a month and want them imported automatically, a subscription app is the better fit. If you have a handful of clients and a few dozen expenses a month, a spreadsheet is faster and costs less.</p>
<h2>Moving your records over</h2>
<ol><li>Export your transactions from your old tool as CSV.</li><li>Paste date, description and amount into the Expenses tab; pick a category from the list (it maps to the Schedule C line or SA103 box for you).</li><li>Add clients on the Clients tab and open invoices on the Invoices tab.</li><li>Open the Dashboard – income, expenses and the set-aside estimate are already there.</li></ol>
<p><img loading="lazy" src="img/01-dashboard.jpg" width="1250" height="1000" alt="Dashboard of the Freelancer Business Tracker spreadsheet"></p>""",
         faq=[("Is QuickBooks Self-Employed discontinued?", "Intuit stopped offering it to new users and suggests QuickBooks Solopreneur instead. Existing users could keep their accounts according to Intuit's support pages."),
              ("Does the spreadsheet connect to my bank?", "No. You type or paste entries. That keeps it simple and private, but it is not automatic."),
              ("Does it work in Google Sheets?", "It was built and tested in desktop Excel. It uses only functions Google Sheets supports, but it has not been tested there, so Excel is the safe choice."),
              ("Is there a subscription?", "No. You pay $12 once and download the files.")])

    page(GUIDES[1][0],
         "Schedule C Spreadsheet Template 2027 – Expense Categories by Line (Excel)",
         "Every Schedule C expense line in one Excel spreadsheet: advertising (line 8), car and truck (9), contract labor (11), office (18), travel (24a), meals (24b) and more. Self-employed expense tracker, $12.",
         "Schedule C spreadsheet: track expenses by the line they go on",
         f"""<p class="lead">Schedule C (Form 1040) asks for business expenses line by line. If you sort each expense into the right line when you record it, year-end is copying totals. Below is the category list the Freelancer Business Tracker uses – each category is tied to a Schedule C line.</p>
{us_table()}
<h2>How the workbook uses it</h2>
<ul>
<li>You pick a category on the Expenses tab; the Tax Summary tab adds the amount to its Schedule C line.</li>
<li>Business meals are counted at the percentage on the Settings tab (50% by default – check the rule for your year).</li>
<li>Car and truck: either log miles at the standard rate (line 9) or log actual costs, usually not both for the same vehicle. The Tax Summary warns you if both are entered.</li>
<li>Home office (line 30) is a single total you enter from Form 8829 or the simplified method.</li>
</ul>
<p><img loading="lazy" src="img/03-tax-summary-us-uk.jpg" width="1250" height="1000" alt="Tax Summary tab with totals by Schedule C line"></p>""",
         faq=[("Which lines does the spreadsheet cover?", "Lines 8, 9, 10, 11, 13, 15, 16b, 16c, 17, 18, 20a, 20b, 21, 22, 23, 24a, 24b, 25, 26, 27b and 30, as listed in the table above."),
              ("Does it fill in Schedule C for me?", "No. It gives you a total per line to copy into your tax software or give to your preparer."),
              ("Can I use it for the 2026 tax year?", "Yes. Change the tax-year start date on the Settings tab to 1 Jan 2026.")])

    page(GUIDES[2][0],
         "UK Sole Trader Spreadsheet – Self-Employed Expenses by SA103 Box (Excel)",
         "Self-employed spreadsheet for UK sole traders: expenses grouped by SA103S and SA103F boxes, invoices, mileage at HMRC rates (55p/25p) and a tax set-aside estimate. Tax year from 6 April. $12 one-time.",
         "UK sole trader spreadsheet, grouped by SA103 box",
         f"""<p class="lead">On your Self Assessment, self-employment expenses go into boxes on the SA103 pages – the short version (SA103S) or the full one (SA103F). The Freelancer Business Tracker groups every expense by both, so you can copy the totals at the end of the tax year.</p>
{uk_table()}
<h2>Things UK users ask</h2>
<ul>
<li><b>Tax year from 6 April.</b> The UK file starts on 6 Apr 2027. Change one cell on Settings to use it for 2026–27.</li>
<li><b>Mileage.</b> Simplified mileage at HMRC rates (55p for the first 10,000 business miles, then 25p; motorcycles 24p for 2026–27) – or actual car costs, not both.</li>
<li><b>Not Making Tax Digital software.</b> It does not send anything to HMRC. If you must use MTD for Income Tax, you need recognised software; this spreadsheet is for your own records and planning.</li>
<li><b>Cash basis.</b> Income counts on the date you were paid.</li>
</ul>
<p><img loading="lazy" src="img/03-tax-summary-us-uk.jpg" width="1250" height="1000" alt="Tax Summary tab with totals by SA103 box"></p>""",
         faq=[("Short or full SA103?", "The workbook shows totals for both. Use the boxes for the form you file."),
              ("Does it work out my Class 4 National Insurance?", "It shows a rough set-aside estimate to help you plan. It is not a tax calculation."),
              ("Is it MTD compatible?", "No. It does not connect to HMRC.")])

    page(GUIDES[3][0],
         "Mileage Log Spreadsheet 2027 – IRS & HMRC Rates (Excel Template)",
         "Business mileage log spreadsheet for Excel: trips, purpose, miles and deduction at the IRS rate (76¢ from 1 Jul 2026) or HMRC rates (55p/25p, motorcycles 24p). Part of the $12 Freelancer Business Tracker.",
         "Mileage log spreadsheet with IRS and HMRC rates",
         """<p class="lead">A mileage log needs the same few columns whether you file in the US or the UK: date, from/to, purpose, business miles and the rate. The Freelancer Business Tracker has a Mileage tab that does the maths and adds the total to your expenses.</p>
<h2>Rates in the file (and where they come from)</h2>
<table><tr><th>Country</th><th>Rate in the workbook</th><th>Source</th></tr>
<tr><td>US</td><td>76¢ per mile (IRS rate from 1 Jul 2026; 72.5¢ from 1 Jan 2026)</td><td>IRS standard mileage rates</td></tr>
<tr><td>UK – car or goods vehicle</td><td>55p for the first 10,000 business miles, then 25p (2026–27)</td><td>gov.uk simplified expenses: vehicles</td></tr>
<tr><td>UK – motorcycle</td><td>24p (2026–27)</td><td>gov.uk simplified expenses: vehicles</td></tr></table>
<p>The 2027 rates had not been published when the file was made. The rate is one input cell with the source written next to it, so you update it when the new rate comes out. If the IRS changes the rate during the year, you can enter a second rate and its start date.</p>
<h2>What the Mileage tab does</h2>
<ul><li>Adds miles per trip and the deduction at the right rate.</li>
<li>UK: switches from 55p to 25p after 10,000 business miles in the tax year (cars and goods vehicles together, in date order).</li>
<li>Trips outside the tax year are listed, not counted; the Tax Summary warns you if you enter both a mileage rate and actual car costs.</li>
<li>Room for 1,500 trips.</li></ul>
<p><img loading="lazy" src="img/04-mileage.jpg" width="1250" height="1000" alt="Mileage log tab of the spreadsheet"></p>""",
         faq=[("Is a spreadsheet mileage log accepted?", "The IRS and HMRC ask you to keep records; they do not require a particular app. Record date, purpose, places and miles for each trip."),
              ("Does it track miles by GPS?", "No. You type each trip, or paste them from another log.")])

    open(os.path.join(DOCS, "style.css"), "w").write(CSS)
    open(os.path.join(DOCS, "index.html"), "w").write(home())
    open(os.path.join(DOCS, "privacy.html"), "w").write(privacy())
    open(os.path.join(DOCS, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    urls = ["", "privacy.html"] + [s for s, _ in GUIDES]
    open(os.path.join(DOCS, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{BASE}{u}</loc></url>" for u in urls) + "</urlset>\n")
    clean_urls()
    print("ok", len(GUIDES), "pages, BASE", BASE)


if __name__ == "__main__":
    main()
