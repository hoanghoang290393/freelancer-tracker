"""Generate the SEO guide pages + sitemap for the FBT sales site.
BASE is the only place the public address lives (change it when the site moves domain)."""
import os, sys, html

BASE = os.environ.get("BASE", "https://hoanghoang290393.github.io/freelancer-tracker/")
BUY = "https://buy.polar.sh/polar_cl_BSb5h1oUbz1KeYysnG76NEbYQcQOUXfcC4kCq3hPoz3"
DOCS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "fbt", "tools"))
from fbt.data import US_CATS, UK_CATS  # same category map the workbook ships with

CTA = f"""<div class="card cta"><h3>Freelancer Business Tracker 2027 – $12 one-time</h3>
<p>Excel workbook for US (Schedule C) and UK (SA103) self-employed people: invoices, time log, expenses, mileage, monthly totals and a tax set-aside estimate. Built and tested in desktop Excel (Windows and Mac).</p>
<p><a class="btn" href="{BUY}">Buy now – $12</a> <a class="btn2" href="https://macappkit.gumroad.com/l/freelancer-tracker-2027" style="display:inline-block;margin-left:8px;padding:.55em 1em;border:2px solid currentColor;border-radius:8px;font-weight:600;text-decoration:none">Or buy on Gumroad</a> <a href="./">See every tab</a></p></div>"""

NOTE = """<p class="small"><b>Not tax advice.</b> This page and the spreadsheet help you keep records and plan. They do not calculate your tax bill. Check the IRS or HMRC rules, or ask a tax professional.</p>"""


def page(slug, title, desc, h1, body, faq=()):
    url = BASE + slug
    ld_faq = ""
    if faq:
        items = ",".join('{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}'
                         % (json_str(q), json_str(a)) for q, a in faq)
        ld_faq = f'<script type="application/ld+json">{{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{items}]}}</script>'
        body += "<h2>Questions</h2>" + "".join(f"<h3>{html.escape(q)}</h3><p>{html.escape(a)}</p>" for q, a in faq)
    out = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<link rel="stylesheet" href="style.css">
<meta property="og:type" content="article"><meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}img/og.jpg"><meta name="twitter:card" content="summary_large_image">
{ld_faq}
</head><body>
<header class="top"><div class="w"><a href="./"><b>Freelancer Business Tracker 2027</b></a><a href="{BUY}">Buy $12</a></div></header>
<main class="w">
<h1>{h1}</h1>
{body}
{CTA}
{NOTE}
<h2>More guides</h2>
<ul>{''.join(f'<li><a href="{s}">{html.escape(t)}</a></li>' for s, t in GUIDES if s != slug)}</ul>
</main>
<footer><div class="w"><a href="./">Home</a> · <a href="privacy.html">Privacy</a> · Not tax advice.</div></footer>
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

    urls = ["", "privacy.html"] + [s for s, _ in GUIDES]
    open(os.path.join(DOCS, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
        + "".join(f"<url><loc>{BASE}{u}</loc></url>" for u in urls) + "</urlset>\n")
    print("ok", len(GUIDES), "pages, BASE", BASE)


if __name__ == "__main__":
    main()
