# Builds the inner pages of andyaltahawi.org from content/*.html.
# The home page (site/index.html) is hand-written and not touched here.
import io, json, os, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
CONTENT = os.path.join(ROOT, "content")
DOMAIN = "https://andyaltahawi.org"
YEAR = datetime.date.today().year

KEYWORDS = [k for k in io.open(os.path.join(ROOT, "tools", "keywords.txt"), encoding="utf-8").read().splitlines() if k]
KW = ", ".join(KEYWORDS)

WA = "https://wa.me/19495292500?text=Hello%20Mr.%20Altahawi%2C%20I%20would%20like%20to%20discuss%20a%20cross-border%20matter."

LOGO = '''<svg width="36" height="36" viewBox="0 0 40 40" aria-hidden="true" fill="none">
<path d="M6 15 L20 5 L34 15 Z" stroke="#1d4ed8" stroke-width="2" stroke-linejoin="round"/>
<rect x="10.5" y="19" width="5" height="14" fill="currentColor"/>
<rect x="24.5" y="19" width="5" height="14" fill="currentColor"/>
<rect x="7" y="35" width="26" height="2" fill="#7a2e3c"/>
</svg>'''

WA_ICON = '<svg viewBox="0 0 32 32" width="28" height="28" fill="currentColor" aria-hidden="true"><path d="M16.004 3.2c-7.06 0-12.8 5.74-12.8 12.8 0 2.26.59 4.46 1.71 6.4L3.2 28.8l6.58-1.67a12.74 12.74 0 0 0 6.22 1.6h.01c7.06 0 12.79-5.74 12.79-12.8 0-3.42-1.33-6.63-3.75-9.05a12.72 12.72 0 0 0-9.05-3.68zm0 23.36h-.01a10.6 10.6 0 0 1-5.4-1.48l-.39-.23-4.02 1.02 1.07-3.92-.25-.4a10.55 10.55 0 0 1-1.63-5.65c0-5.86 4.77-10.63 10.64-10.63 2.84 0 5.51 1.11 7.52 3.12a10.57 10.57 0 0 1 3.11 7.52c0 5.87-4.77 10.65-10.64 10.65zm5.83-7.97c-.32-.16-1.89-.93-2.18-1.04-.29-.11-.5-.16-.72.16-.21.32-.82 1.04-1.01 1.25-.19.21-.37.24-.69.08-.32-.16-1.35-.5-2.57-1.59-.95-.85-1.59-1.9-1.78-2.22-.19-.32-.02-.49.14-.65.14-.14.32-.37.48-.56.16-.19.21-.32.32-.53.11-.21.05-.4-.03-.56-.08-.16-.72-1.73-.98-2.37-.26-.62-.52-.54-.72-.55l-.61-.01c-.21 0-.56.08-.85.4-.29.32-1.12 1.09-1.12 2.66 0 1.57 1.14 3.08 1.3 3.29.16.21 2.25 3.44 5.45 4.82.76.33 1.36.53 1.82.67.77.24 1.46.21 2.01.13.61-.09 1.89-.77 2.16-1.52.27-.75.27-1.38.19-1.52-.08-.13-.29-.21-.61-.37z"/></svg>'

NAV_LINKS = [
    ("/cross-border-practice/", "The practice"),
    ("/capital-markets-history/", "The markets"),
    ("/direct-exchange-listings/", "Direct listings"),
    ("/regulation-a-plus/", "Offerings"),
    ("/about/", "About"),
    ("/record/", "Record"),
]
MENU_LINKS = [
    ("/", "Home"),
    ("/about/", "About Andy Altahawi"),
    ("/cross-border-practice/", "Cross-border legal practice"),
    ("/capital-markets-history/", "Capital markets history"),
    ("/direct-exchange-listings/", "Direct exchange listings"),
    ("/regulation-a-plus/", "Regulation A+ & offerings"),
    ("/record/", "Record & regulatory history"),
    ("/sec-comments/", "Public SEC comments"),
    ("/gallery/", "Gallery"),
    ("/contact/", "Contact"),
    ("/sitemap/", "Sitemap"),
]


def nav(slug):
    path = "/" if slug == "" else "/" + slug + "/"
    links = "\n".join(
        f'\t\t\t\t<a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{l}</a>'
        for h, l in NAV_LINKS)
    menu = "\n".join(
        f'\t\t\t<a href="{h}"{" aria-current=\"page\"" if h == path else ""}>{l}</a>'
        for h, l in MENU_LINKS)
    return f'''<a class="skip-link" href="#main">Skip to content</a>
\t<nav class="site-nav" aria-label="Main">
\t\t<div class="nav-pill">
\t\t\t<a class="brand" href="/" aria-label="Andy Altahawi, home">
\t\t\t\t{LOGO}
\t\t\t\t<span class="brand-name">Andy Altahawi<small>Cross-border counsel &middot; Capital markets</small></span>
\t\t\t</a>
\t\t\t<div class="nav-links">
{links}
\t\t\t</div>
\t\t\t<a class="nav-cta" href="/contact/">Request a consultation</a>
\t\t\t<button class="nav-toggle" type="button" aria-label="Menu" aria-expanded="false">
\t\t\t\t<svg width="22" height="22" viewBox="0 0 22 22" stroke="currentColor" stroke-width="2" stroke-linecap="round"><line class="l1" x1="3" y1="6" x2="19" y2="6"/><line class="l2" x1="3" y1="11" x2="19" y2="11"/><line class="l3" x1="3" y1="16" x2="19" y2="16"/></svg>
\t\t\t</button>
\t\t</div>
\t</nav>
\t<div class="mobile-menu">
{menu}
\t</div>'''


FOOTER = f'''<footer class="site-footer">
\t\t<div class="container">
\t\t\t<div class="footer-grid">
\t\t\t\t<div class="footer-brand">
\t\t\t\t\t<a class="brand" href="/">{LOGO}<span class="brand-name">Andy Altahawi<small>Cross-border counsel &middot; Capital markets</small></span></a>
\t\t\t\t\t<p>The organizational home of Andy Altahawi's two disciplines: a cross-border legal practice conducted since 1988 in co-counsel with U.S.-admitted, European, and other international attorneys, and a capital markets history that began on Wall Street in 1994.</p>
\t\t\t\t</div>
\t\t\t\t<div>
\t\t\t\t\t<h4>The practice</h4>
\t\t\t\t\t<ul>
\t\t\t\t\t\t<li><a href="/cross-border-practice/">Cross-border legal practice</a></li>
\t\t\t\t\t\t<li><a href="/capital-markets-history/">Capital markets history</a></li>
\t\t\t\t\t\t<li><a href="/direct-exchange-listings/">Direct exchange listings</a></li>
\t\t\t\t\t\t<li><a href="/regulation-a-plus/">Regulation A+ &amp; offerings</a></li>
\t\t\t\t\t</ul>
\t\t\t\t</div>
\t\t\t\t<div>
\t\t\t\t\t<h4>The record</h4>
\t\t\t\t\t<ul>
\t\t\t\t\t\t<li><a href="/about/">About</a></li>
\t\t\t\t\t\t<li><a href="/record/">Record &amp; regulatory history</a></li>
\t\t\t\t\t\t<li><a href="/record/longfin-statement/">The Longfin matter</a></li>
\t\t\t\t\t\t<li><a href="/sec-comments/">Public SEC comments</a></li>
\t\t\t\t\t\t<li><a href="/gallery/">Gallery</a></li>
\t\t\t\t\t</ul>
\t\t\t\t</div>
\t\t\t\t<div>
\t\t\t\t\t<h4>Contact</h4>
\t\t\t\t\t<ul>
\t\t\t\t\t\t<li><a href="mailto:info@directlylisted.com">info@directlylisted.com</a></li>
\t\t\t\t\t\t<li><a href="{WA}" target="_blank" rel="noopener">WhatsApp +1 949-529-2500</a></li>
\t\t\t\t\t\t<li><a href="/contact/">Contact form</a></li>
\t\t\t\t\t\t<li><a href="/sitemap/">Sitemap</a></li>
\t\t\t\t\t\t<li><a href="https://andyaltahawi.com">andyaltahawi.com</a></li>
\t\t\t\t\t</ul>
\t\t\t\t</div>
\t\t\t</div>
\t\t\t<div class="footer-legal">
\t\t\t\t<p><strong>Important message:</strong> Andy Altahawi is an international non-U.S. attorney and capital markets consultant. Neither he nor Adamson Brothers Corp. is a registered broker-dealer, investment adviser or funding portal. All securities offerings discussed on this site are issuer-driven and issuer-directed: each issuer conducts, controls, and remains responsible for its own offering, and the practice's role is advisory. Matters requiring U.S. legal advice or legal opinions are handled by U.S.-admitted counsel. Nothing on this website constitutes legal, investment, or tax advice, an offer to sell securities, or a solicitation of an offer to buy securities. Visitors should consult their own qualified advisors before acting on any information presented here.</p>
\t\t\t\t<p>&copy; {YEAR} Andy Altahawi &middot; Adamson Brothers Corp. &middot; All rights reserved. &middot; <a href="/record/">Regulatory history</a> &middot; <a href="/sitemap/">Sitemap</a></p>
\t\t\t</div>
\t\t</div>
\t</footer>
\t<a class="wa-float" href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp +1 949-529-2500" title="WhatsApp +1 949-529-2500">{WA_ICON}</a>
\t<script src="/js/main.js" defer></script>'''


def json_ld(slug):
    graph = {
        "@context": "https://schema.org",
        "@graph": [
            {"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/",
             "name": "Andy Altahawi | Cross-Border Counsel & Capital Markets", "keywords": KW},
            {"@type": "Person", "@id": "https://andyaltahawi.com/#andy-altahawi",
             "name": "Andy Altahawi",
             "jobTitle": "International Attorney (non-U.S.), Cross-Border Co-Counsel, Listing Advisor",
             "worksFor": {"@type": "Organization", "name": "Adamson Brothers Corp.",
                          "address": {"@type": "PostalAddress", "streetAddress": "1621 Central Avenue",
                                      "addressLocality": "Cheyenne", "addressRegion": "WY",
                                      "postalCode": "82001", "addressCountry": "US"}},
             "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Cairo University Law School"},
                          {"@type": "CollegeOrUniversity", "name": "University of Szeged"}],
             "knowsAbout": ["cross-border legal practice", "co-counsel with U.S.-admitted attorneys",
                            "co-counsel with European attorneys", "cross-border corporate structuring",
                            "international commercial arbitration", "capital markets history",
                            "NASDAQ direct listing", "NYSE direct listing", "Direct exchange listing",
                            "issuer-driven Regulation A+ offerings", "Mini-IPO", "Going public without an IPO",
                            "Regulation D", "Regulation S", "S-1 registration", "foreign issuer U.S. listings"],
             "url": DOMAIN + "/about/",
             "image": DOMAIN + "/img/gallery/andy-altahawi-boardroom-portrait.jpg",
             "sameAs": ["https://www.linkedin.com/company/directly-listed"]},
            {"@type": "LegalService", "@id": DOMAIN + "/#service",
             "name": "Andy Altahawi | Cross-Border Legal Practice & Capital Markets Advisory",
             "description": "The organized practice of an international non-U.S. attorney: cross-border legal matters in coordinated co-counsel with U.S.-admitted, European, and other international attorneys, alongside listing advisory, grounded in a three-decade capital markets history, for issuer-driven NASDAQ and NYSE direct exchange listings and Regulation A+ offerings.",
             "url": DOMAIN + "/",
             "image": DOMAIN + "/img/gallery/andy-altahawi-boardroom-portrait.jpg",
             "email": "info@directlylisted.com", "telephone": "+1-949-529-2500",
             "founder": {"@id": "https://andyaltahawi.com/#andy-altahawi"},
             "areaServed": [{"@type": "Country", "name": "United States"},
                            {"@type": "Country", "name": "United Kingdom"},
                            "Europe", "Middle East", "North Africa", "Asia-Pacific", "Worldwide"],
             "serviceType": ["Cross-Border Legal Practice", "Co-Counsel with U.S.-Admitted Attorneys",
                             "Co-Counsel with European & International Attorneys", "Cross-Border Capital Markets",
                             "International Commercial Arbitration", "Cross-Border Corporate Structuring",
                             "Direct NASDAQ Listings", "Direct NYSE Listings",
                             "Issuer-Driven Regulation A+ Offerings", "Mini-IPO Advisory",
                             "S-1 Registration Support", "Listing Readiness Assessment"]},
        ],
    }
    return '<script type="application/ld+json">' + json.dumps(graph, ensure_ascii=False) + "</script>"


# slug -> (title, meta description, canonical override)
PAGES = {
    "about": (
        "About Andy Altahawi | International Attorney & Capital Markets Veteran",
        "About Andy Altahawi: international attorney admitted 1988 (Cairo University Law School, 1986; Ph.D. in Finance, University of Szeged), SVP of Investment Banking at Prudential Securities (1994 to 1998), founder of Adamson Brothers (SEC/FINRA broker-dealer 1998 to 2007, CRD #46684). Two careers, deliberately organized into one cross-border practice.",
        None),
    "cross-border-practice": (
        "The Cross-Border Legal Practice | Andy Altahawi",
        "The cross-border legal practice of Andy Altahawi: one counsel coordinating matters across legal systems in co-counsel with U.S.-admitted, European, Middle Eastern, and Asian attorneys. Capital markets, corporate structuring, international arbitration, and governance in every jurisdiction a transaction touches.",
        None),
    "capital-markets-history": (
        "A Capital Markets History | Andy Altahawi",
        "A Capital Markets History: Andy Altahawi's three decades in the U.S. securities industry. Senior Vice President of Investment Banking at Prudential Securities (1994 to 1998), founder of the SEC/FINRA broker-dealer Adamson Brothers (1998 to 2007, no customer complaints or FINRA/NASD citations), and the listing advisory practice behind today's issuer-driven direct exchange listings and Regulation A+ offerings.",
        None),
    "direct-exchange-listings": (
        "Direct Exchange Listings on NASDAQ & NYSE | Andy Altahawi",
        "Direct exchange listings on NASDAQ and NYSE: going public without an IPO. Market-set pricing, no lock-up, no underwriting discount. NASDAQ and NYSE direct listing requirements, uplistings from OTC markets, and the cross-border structuring behind an international issuer's own U.S. listing.",
        None),
    "regulation-a-plus": (
        "Regulation A+ & Cross-Border Offerings | Andy Altahawi",
        "Regulation A+ Tier 2 issuer-driven offerings up to $75 million, the JOBS Act mini-IPO. Testing the waters, Form 1-A, SEC qualification, and pairing an issuer's public raise with a NASDAQ or NYSE listing. Plus S-1, Reg D 506(b)/506(c), and Reg S offshore tracks for cross-border issuers.",
        None),
    "record": (
        "Record and Regulatory History | Andy Altahawi",
        "Record and Regulatory History of Andy Altahawi: the four-decade career record with primary sources, maintained on his official website andyaltahawi.com.",
        "https://andyaltahawi.com/record/"),
    "record/longfin-statement": (
        "The Longfin Matter, Statement | Andy Altahawi",
        "Mr. Altahawi's statement concerning the Longfin matter is published on his official website, andyaltahawi.com.",
        "https://andyaltahawi.com/record/longfin-statement/"),
    "sec-comments": (
        "Andy Altahawi Public SEC Comments on Certain Regulations",
        "Andy Altahawi public SEC comments on certain regulations discussed in the public discourse: the Trade-Through Rule and locked and crossed markets provisions of Regulation NMS (S7-2026-20), the 24-hour trading roundtable (4-913), electronic delivery under the federal securities laws (S7-2026-25), and Regulation Crypto Assets (S7-2026-27), with each full comment letter as filed (PDF).",
        None),
    "contact": (
        "Contact Andy Altahawi | Confidential Consultation",
        "Contact Andy Altahawi for confidential consultations on cross-border legal matters, NASDAQ and NYSE direct listings, and issuer-driven Regulation A+ offerings. Attorney and law firm co-counsel inquiries welcome. Email info@directlylisted.com or WhatsApp +1 949-529-2500.",
        None),
    "gallery": (
        "Gallery | Andy Altahawi",
        "Photo gallery of Andy Altahawi: at the New York Stock Exchange, the NASDAQ MarketSite in Times Square, on Wall Street, and at the cross-border practice's desk in Dubai.",
        None),
    "sitemap": (
        "Sitemap | Andy Altahawi",
        "Sitemap of andyaltahawi.org: the cross-border legal practice, the capital markets history, direct exchange listings, Regulation A+ offerings, the regulatory record, public SEC comments, gallery, and contact.",
        None),
}

# slug -> (kicker, h1, note line under the h1)
HEADERS = {
    "about": ("About", "About Andy Altahawi",
              "International attorney since 1988 &middot; U.S. capital markets since 1994 &middot; One organized practice"),
    "cross-border-practice": ("Pillar I &middot; Since 1988", "The cross-border legal practice",
                              "Co-counsel with U.S., European &amp; international attorneys"),
    "capital-markets-history": ("Pillar II &middot; Since 1994", "A capital markets history",
                                "Wall Street, 1994, to listing advisory today"),
    "direct-exchange-listings": ("NASDAQ &amp; NYSE", "Direct exchange listings",
                                 "Going public without an IPO"),
    "regulation-a-plus": ("The JOBS Act toolkit", "Regulation A+ &amp; cross-border offerings",
                          "The \u201cmini-IPO\u201d and the issuer-driven offering toolkit"),
    "record": ("Published record", "Record and regulatory history", ""),
    "record/longfin-statement": ("Statement", "The Longfin matter", ""),
    "sec-comments": ("Public rulemaking participation", "Public SEC comments on certain regulations",
                     "Comment letters on file with the SEC &middot; 2026"),
    "contact": ("Confidential &middot; Without obligation", "Contact the practice", ""),
    "gallery": ("The principal", "Gallery", ""),
    "sitemap": ("Orientation", "Sitemap", ""),
}


def head(slug, title, desc, canonical, og_image=None):
    og = og_image or (DOMAIN + "/img/gallery/andy-altahawi-boardroom-portrait.jpg")
    url = DOMAIN + "/" if slug == "" else f"{DOMAIN}/{slug}/"
    return f'''<meta charset="utf-8">
\t<meta name="viewport" content="width=device-width, initial-scale=1">
\t<title>{title}</title>
\t<meta name="description" content="{desc}">
\t<meta name="keywords" content="{KW}">
\t<link rel="canonical" href="{canonical or url}">
\t<meta property="og:type" content="website">
\t<meta property="og:site_name" content="Andy Altahawi | Cross-Border Counsel &amp; Capital Markets">
\t<meta property="og:title" content="{title}">
\t<meta property="og:description" content="{desc}">
\t<meta property="og:url" content="{url}">
\t<meta property="og:image" content="{og}">
\t<meta name="twitter:card" content="summary_large_image">
\t<meta name="twitter:title" content="{title}">
\t<meta name="twitter:description" content="{desc}">
\t<meta name="twitter:image" content="{og}">
\t<link rel="icon" type="image/svg+xml" href="/favicon.svg">
\t<link rel="preconnect" href="https://fonts.googleapis.com">
\t<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
\t<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap" rel="stylesheet">
\t<link rel="stylesheet" href="/css/site.css">
\t{json_ld(slug)}'''


def page_shell(slug, body):
    title, desc, canonical = PAGES[slug]
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
\t{head(slug, title, desc, canonical)}
</head>
<body>
\t{nav(slug)}
\t<main id="main">
{body}
\t</main>
\t{FOOTER}
</body>
</html>
'''


def page_hero(slug, cta=True):
    kicker, h1, note = HEADERS[slug]
    note_html = f'\n\t\t\t<p class="published-note">{note}</p>' if note else ""
    return f'''\t<section class="page-hero">
\t\t<div class="container">
\t\t\t<span class="kicker">{kicker}</span>
\t\t\t<h1>{h1}</h1>{note_html}
\t\t</div>
\t</section>'''


def article_page(slug, content_name=None):
    content = io.open(os.path.join(CONTENT, (content_name or slug.split("/")[-1]) + ".html"),
                      encoding="utf-8").read().strip()
    body = f'''{page_hero(slug)}
\t<section class="page-body">
\t\t<div class="container">
\t\t\t<article class="entry">
{content}
\t\t\t</article>
\t\t</div>
\t</section>'''
    return page_shell(slug, body)


PHOTOS = [
    ("andy-altahawi-boardroom-portrait.jpg", "Andy Altahawi, boardroom portrait",
     "Andy Altahawi, international attorney and capital markets veteran; the principal of the practice organized on this site.", ""),
    ("andy-altahawi-nyse-opening-bell.jpg", "Andy Altahawi, NYSE opening bell",
     "Andy Altahawi at the New York Stock Exchange opening bell, the moment every listing engagement works toward.", "object-position:45% 25%;"),
    ("andy-altahawi-wall-street.jpg", "Andy Altahawi, Wall Street",
     "Andy Altahawi on Wall Street outside the New York Stock Exchange, where his U.S. capital markets career began in 1994.", ""),
    ("andy-altahawi-nasdaq-marketsite.jpg", "Andy Altahawi, NASDAQ MarketSite",
     "Andy Altahawi at the NASDAQ MarketSite in Times Square, the destination for many cross-border issuer clients.", ""),
    ("andy-altahawi-conference-room.jpg", "Andy Altahawi, in conference",
     "Andy Altahawi leading a listing-readiness session: exchange qualification, governance, and timeline, planned deal by deal.", "object-position:50% 18%;"),
    ("andy-altahawi-nyse-office.jpg", "Andy Altahawi, above the Exchange",
     "Andy Altahawi in conference overlooking the New York Stock Exchange facade on Broad Street.", ""),
    ("andy-altahawi-exchange-wall.jpg", "Andy Altahawi, welcoming issuers",
     "Andy Altahawi in the NASDAQ boardroom above Times Square, welcoming founders exploring the path to a U.S. listing.", ""),
    ("andy-altahawi-nasdaq-office.jpg", "Andy Altahawi, at work above Times Square",
     "Andy Altahawi working above the NASDAQ MarketSite: filings, listing applications, and issuer files in motion.", "object-position:50% 30%;"),
    ("andy-altahawi-executive-desk.jpg", "Andy Altahawi, Manhattan evening",
     "Andy Altahawi at his desk against the Manhattan skyline, the working end of a practice that spans time zones.", "object-position:50% 22%;"),
    ("andy-altahawi-dubai-nasdaq.jpg", "Andy Altahawi, cross-border desk, Dubai",
     "Andy Altahawi at the Dubai desk, structuring international companies for NASDAQ and NYSE listings across borders.", ""),
    ("andy-altahawi-dubai-office.jpg", "Andy Altahawi, Dubai office",
     "Andy Altahawi in Dubai, with the Burj Khalifa behind him: the MENA pillar of the cross-border practice.", ""),
    ("andy-altahawi-dubai-cafe.jpg", "Andy Altahawi, Downtown Dubai",
     "Andy Altahawi in Downtown Dubai, between meetings with Gulf-region issuers and counsel.", "object-position:50% 20%;"),
    ("andy-altahawi-wall-street-walk.jpg", "Andy Altahawi, on Wall Street",
     "Andy Altahawi on Wall Street, a few steps from the Exchange.", ""),
    ("andy-altahawi-central-park.jpg", "Andy Altahawi, Central Park",
     "Andy Altahawi in Central Park, against the Midtown skyline.", ""),
    ("andy-altahawi-central-park-autumn.jpg", "Andy Altahawi, autumn in the park",
     "Andy Altahawi walking Central Park in autumn: New York, where Adamson Brothers was founded in 1998.", ""),
]


def gallery_page():
    items = []
    for fn, alt, cap, pos in PHOTOS:
        style = f' style="{pos}"' if pos else ""
        items.append(f'''\t\t\t\t<figure class="g-item reveal">
\t\t\t\t\t<img src="/img/gallery/{fn}" alt="{alt}"{style} loading="lazy">
\t\t\t\t\t<figcaption><b>{alt}</b><span>{cap}</span></figcaption>
\t\t\t\t</figure>''')
    body = f'''{page_hero("gallery")}
\t<section class="page-body">
\t\t<div class="container">
\t\t\t<article class="entry">
\t\t\t\t<p class="lead">Andy Altahawi at the exchanges, at the desk, and across borders: from the New York Stock Exchange and the NASDAQ MarketSite to the cross-border practice in Dubai.</p>
\t\t\t</article>
\t\t\t<div class="gallery-grid">
{chr(10).join(items)}
\t\t\t</div>
\t\t</div>
\t</section>'''
    return page_shell("gallery", body)


def contact_page():
    body = f'''{page_hero("contact")}
\t<section class="page-body">
\t\t<div class="container">
\t\t\t<div class="contact-grid">
\t\t\t\t<div class="contact-form">
\t\t\t\t\t<article class="entry">
\t\t\t\t\t\t<p class="lead">Consultations on cross-border legal matters, direct exchange listings, and issuer-driven Regulation A+ offerings are confidential and without obligation. Attorneys and firms seeking cross-border co-counsel are welcome; conflicts are checked before any substance is discussed.</p>
\t\t\t\t\t</article>
\t\t\t\t\t<form id="contact-form" method="post" action="#" novalidate>
\t\t\t\t\t\t<p class="hp-field" aria-hidden="true"><label>Website<input type="text" name="website" tabindex="-1" autocomplete="off"></label></p>
\t\t\t\t\t\t<div class="row">
\t\t\t\t\t\t\t<div>
\t\t\t\t\t\t\t\t<label for="aa-first">First name *</label>
\t\t\t\t\t\t\t\t<input id="aa-first" type="text" name="first" required autocomplete="given-name">
\t\t\t\t\t\t\t</div>
\t\t\t\t\t\t\t<div>
\t\t\t\t\t\t\t\t<label for="aa-last">Last name</label>
\t\t\t\t\t\t\t\t<input id="aa-last" type="text" name="last" autocomplete="family-name">
\t\t\t\t\t\t\t</div>
\t\t\t\t\t\t</div>
\t\t\t\t\t\t<div class="row">
\t\t\t\t\t\t\t<div>
\t\t\t\t\t\t\t\t<label for="aa-email">Email *</label>
\t\t\t\t\t\t\t\t<input id="aa-email" type="email" name="email" required autocomplete="email">
\t\t\t\t\t\t\t</div>
\t\t\t\t\t\t\t<div>
\t\t\t\t\t\t\t\t<label for="aa-phone">Phone / WhatsApp</label>
\t\t\t\t\t\t\t\t<input id="aa-phone" type="tel" name="phone" autocomplete="tel">
\t\t\t\t\t\t\t</div>
\t\t\t\t\t\t</div>
\t\t\t\t\t\t<label for="aa-message">How can we help? *</label>
\t\t\t\t\t\t<textarea id="aa-message" name="message" rows="6" required></textarea>
\t\t\t\t\t\t<button type="submit" class="btn btn-primary">Send the message</button>
\t\t\t\t\t\t<p class="form-note">The form opens your own email app addressed to info@directlylisted.com. Nothing is posted or stored on this site.</p>
\t\t\t\t\t</form>
\t\t\t\t</div>
\t\t\t\t<aside class="contact-aside">
\t\t\t\t\t<div class="card">
\t\t\t\t\t\t<h3>Direct lines</h3>
\t\t\t\t\t\t<p><strong>Email:</strong> <a href="mailto:info@directlylisted.com">info@directlylisted.com</a><br>
\t\t\t\t\t\t<strong>WhatsApp:</strong> <a href="{WA}" target="_blank" rel="noopener">+1 949-529-2500</a></p>
\t\t\t\t\t</div>
\t\t\t\t\t<div class="card">
\t\t\t\t\t\t<h3>For companies</h3>
\t\t\t\t\t\t<p>A sentence or two about your company, its jurisdictions, whether financials are audited, and the objective (a U.S. listing, a cross-border issuer-driven offering, or a structuring question). That is enough for a first conversation.</p>
\t\t\t\t\t</div>
\t\t\t\t\t<div class="card">
\t\t\t\t\t\t<h3>For attorneys &amp; firms</h3>
\t\t\t\t\t\t<p>Cross-border co-counsel inquiries are welcome: describe the matter's jurisdictions and posture, and where the cross-border or U.S. capital markets piece sits. Conflicts are checked before any substance is discussed.</p>
\t\t\t\t\t</div>
\t\t\t\t</aside>
\t\t\t</div>
\t\t</div>
\t</section>'''
    return page_shell("contact", body)


def sitemap_page():
    cols = [
        ("The practice", [("/", "Home"), ("/cross-border-practice/", "Cross-border legal practice"),
                          ("/capital-markets-history/", "Capital markets history"),
                          ("/direct-exchange-listings/", "Direct exchange listings"),
                          ("/regulation-a-plus/", "Regulation A+ & offerings")]),
        ("The record", [("/about/", "About Andy Altahawi"), ("/record/", "Record & regulatory history"),
                        ("/record/longfin-statement/", "The Longfin matter"),
                        ("/sec-comments/", "Public SEC comments"), ("/gallery/", "Gallery")]),
        ("Contact", [("/contact/", "Contact the practice"),
                     ("mailto:info@directlylisted.com", "info@directlylisted.com"),
                     (WA, "WhatsApp +1 949-529-2500"),
                     ("https://andyaltahawi.com", "andyaltahawi.com (official record)")]),
    ]
    cards = []
    for title, links in cols:
        lis = "\n".join(f'\t\t\t\t\t\t<li><a href="{h}">{l}</a></li>' for h, l in links)
        cards.append(f'''\t\t\t\t<div class="card">
\t\t\t\t\t<h3>{title}</h3>
\t\t\t\t\t<ul>
{lis}
\t\t\t\t\t</ul>
\t\t\t\t</div>''')
    body = f'''{page_hero("sitemap")}
\t<section class="page-body">
\t\t<div class="container">
\t\t\t<article class="entry"><p class="lead">Every page on this site, in one place.</p></article>
\t\t\t<div class="sitemap-grid">
{chr(10).join(cards)}
\t\t\t</div>
\t\t</div>
\t</section>'''
    return page_shell("sitemap", body)


def notfound_page():
    title = "Page not found | Andy Altahawi"
    desc = "The page you were looking for is not here. Every page on andyaltahawi.org is listed on the sitemap."
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
\t{head("sitemap", title, desc, DOMAIN + "/sitemap/")}
\t<meta name="robots" content="noindex">
</head>
<body>
\t{nav("__none__")}
\t<main id="main">
\t<section class="notfound">
\t\t<div class="container">
\t\t\t<h1>404</h1>
\t\t\t<p class="title-2" style="margin-bottom:24px;">That page is not here. The practice, the history, and the record all are.</p>
\t\t\t<div class="hero-actions">
\t\t\t\t<a class="btn btn-primary" href="/">Back to the home page</a>
\t\t\t\t<a class="btn btn-ghost" href="/sitemap/">See every page</a>
\t\t\t</div>
\t\t</div>
\t</section>
\t</main>
\t{FOOTER}
</body>
</html>
'''


HOME_TITLE = "Andy Altahawi | Cross-Border Counsel & Capital Markets"
HOME_DESC = ("Andy Altahawi: two disciplines, one organized practice. A cross-border legal practice "
             "in co-counsel with U.S.-admitted, European, and other international attorneys, and a "
             "three-decade capital markets history behind issuer-driven direct exchange listings on "
             "NASDAQ and NYSE and Regulation A+ offerings.")

EXCHANGE_WALL = '''<div class="exchange-wall" aria-hidden="true">
\t\t<svg class="ew-far" viewBox="0 0 1440 240" preserveAspectRatio="xMidYMax slice" xmlns="http://www.w3.org/2000/svg">
\t\t\t<g fill="#e4e6ea">
\t\t\t\t<rect x="-40" y="150" width="360" height="90"/><rect x="-20" y="118" width="300" height="34"/>
\t\t\t\t<rect x="1150" y="140" width="330" height="100"/><rect x="1180" y="106" width="270" height="36"/>
\t\t\t\t<rect x="360" y="170" width="130" height="70"/><rect x="960" y="164" width="150" height="76"/>
\t\t\t</g>
\t\t</svg>
\t\t<svg class="ew-near" viewBox="0 0 1440 240" preserveAspectRatio="xMidYMax meet" xmlns="http://www.w3.org/2000/svg">
\t\t\t<g fill="#d6d9de">
\t\t\t\t<rect x="380" y="228" width="680" height="12"/><rect x="400" y="218" width="640" height="12"/><rect x="420" y="208" width="600" height="12"/>
\t\t\t\t<rect x="452" y="96" width="26" height="116"/><rect x="446" y="90" width="38" height="8"/><rect x="448" y="204" width="34" height="8"/>
\t\t\t\t<rect x="530" y="96" width="26" height="116"/><rect x="524" y="90" width="38" height="8"/><rect x="526" y="204" width="34" height="8"/>
\t\t\t\t<rect x="608" y="96" width="26" height="116"/><rect x="602" y="90" width="38" height="8"/><rect x="604" y="204" width="34" height="8"/>
\t\t\t\t<rect x="686" y="96" width="26" height="116"/><rect x="680" y="90" width="38" height="8"/><rect x="682" y="204" width="34" height="8"/>
\t\t\t\t<rect x="764" y="96" width="26" height="116"/><rect x="758" y="90" width="38" height="8"/><rect x="760" y="204" width="34" height="8"/>
\t\t\t\t<rect x="842" y="96" width="26" height="116"/><rect x="836" y="90" width="38" height="8"/><rect x="838" y="204" width="34" height="8"/>
\t\t\t\t<rect x="920" y="96" width="26" height="116"/><rect x="914" y="90" width="38" height="8"/><rect x="916" y="204" width="34" height="8"/>
\t\t\t\t<rect x="998" y="96" width="26" height="116"/><rect x="992" y="90" width="38" height="8"/><rect x="994" y="204" width="34" height="8"/>
\t\t\t\t<rect x="436" y="74" width="604" height="18"/>
\t\t\t\t<path d="M420 74 L738 8 L1056 74 Z"/>
\t\t\t\t<rect x="330" y="150" width="106" height="90"/><rect x="1040" y="150" width="106" height="90"/>
\t\t\t</g>
\t\t\t<path d="M420 74 L738 8 L1056 74" fill="none" stroke="#7a2e3c" stroke-width="2" opacity="0.55"/>
\t\t</svg>
\t</div>'''

CARDS = [
    ("I", "Cross-border capital markets", "Foreign issuers entering the U.S. public markets: structure, disclosure coordination, and admitted co-counsel in every jurisdiction the offering touches.", "/cross-border-practice/"),
    ("II", "Direct exchange listings", "NASDAQ and NYSE listings without a traditional underwritten IPO: market-set pricing, no lock-up, no underwriting discount. Listing readiness through the first day of trading.", "/direct-exchange-listings/"),
    ("III", "Regulation A+ &amp; offerings", "Tier 2 Regulation A+ \u201cmini-IPO\u201d issuer-driven offerings up to $75 million, S-1 registrations, Regulation D placements, and Regulation S offshore tracks, fitted to the issuer's own capital plan.", "/regulation-a-plus/"),
    ("IV", "Co-counsel with global attorneys", "Coordinated engagements with U.S.-admitted, European, and other international attorneys: one matter, several legal systems, one team, one timetable.", "/cross-border-practice/"),
    ("V", "Corporate structuring", "Holding companies, redomiciliations, and governance alignment for groups operating across borders, built so the structure survives regulators, auditors, and exchanges.", "/cross-border-practice/"),
    ("VI", "International arbitration", "Commercial arbitration and dispute counsel in cross-border matters: contract disputes, shareholder matters, and enforcement questions spanning legal systems.", "/cross-border-practice/"),
]

ATLAS = [
    ("United States", "Listing advisory and consultancy for NASDAQ and NYSE, with all U.S. legal advice and opinions provided in co-counsel with U.S.-admitted securities attorneys."),
    ("United Kingdom &amp; Europe", "Co-counsel relationships with European capital markets and corporate attorneys: cross-listings, holding structures, and European issuers approaching the U.S. exchanges."),
    ("Middle East &amp; North Africa", "A legal practice rooted in the region since 1988: corporate structuring, commercial arbitration, and governance counsel for family groups and companies expanding westward."),
    ("Asia-Pacific &amp; beyond", "Coordination with local counsel for Asian and other international issuers seeking U.S. market access: one team, one timetable, admitted advice in every seat."),
]

ERAS = [
    ("1986", "Law degree, Cairo University Law School; admitted to the Egyptian Bar in 1988, where the international legal practice begins"),
    ("1994", "Senior Vice President, Investment Banking, Prudential Securities"),
    ("1998", "Founds Adamson Brothers, Inc., an SEC- and FINRA-registered broker-dealer (CRD #46684)"),
    ("Today", "Listing advisory and cross-border co-counsel: the two pillars, organized"),
]

STEPS = [
    ("i", "Prepare", "Corporate housekeeping, audited financials, governance build-out, and the disclosure document (a Regulation A+ Form 1-A or an S-1 registration statement) prepared and filed with the SEC."),
    ("ii", "Qualify", "Meeting the exchange's quantitative and governance standards: shareholder counts, public float, market value, and share price, coordinated with the SEC review process through qualification or effectiveness."),
    ("iii", "List", "Exchange application, listing approval, and the first day of trading, with the opening price discovered by the market itself, not fixed by an underwriting syndicate the night before."),
]


def home_page():
    cards = "\n".join(f'''\t\t\t\t<div class="card reveal">
\t\t\t\t\t<span class="card-num">{n}</span>
\t\t\t\t\t<h3>{t}</h3>
\t\t\t\t\t<p>{d}</p>
\t\t\t\t\t<a class="more" href="{h}">Learn more &rarr;</a>
\t\t\t\t</div>''' for n, t, d, h in CARDS)
    atlas = "\n".join(f'''\t\t\t\t<div class="atlas-row reveal">
\t\t\t\t\t<h3>{t}</h3>
\t\t\t\t\t<p>{d}</p>
\t\t\t\t</div>''' for t, d in ATLAS)
    eras = "\n".join(f'''\t\t\t\t<div class="era reveal">
\t\t\t\t\t<b>{y}</b>
\t\t\t\t\t<span>{d}</span>
\t\t\t\t</div>''' for y, d in ERAS)
    steps = "\n".join(f'''\t\t\t\t<div class="card reveal">
\t\t\t\t\t<span class="card-num">{n}</span>
\t\t\t\t\t<h3>{t}</h3>
\t\t\t\t\t<p>{d}</p>
\t\t\t\t</div>''' for n, t, d in STEPS)
    body = f'''\t<section class="hero">
\t{EXCHANGE_WALL}
\t\t<div class="container">
\t\t\t<span class="kicker">Est. 1988 &middot; Cross-border law &middot; Est. 1994 &middot; Capital markets</span>
\t\t\t<h1>Two disciplines.<br>One organized practice.</h1>
\t\t\t<p class="hero-sub">Andy Altahawi has spent four decades building two careers that most professionals keep separate: a cross-border legal practice, conducted since 1988 in co-counsel with U.S.-admitted, European, and other international attorneys, and a capital markets history that began on Wall Street in 1994. This site is where the two halves are organized into one practice: legal matters and public-market transactions that cross borders, run by one coordinated team.</p>
\t\t\t<div class="hero-actions">
\t\t\t\t<a class="btn btn-primary" href="/contact/">Request a confidential consultation</a>
\t\t\t\t<a class="btn btn-ghost" href="/cross-border-practice/">Explore the practice</a>
\t\t\t</div>
\t\t\t<div class="hero-proof">
\t\t\t\t<span><b>Bar admission 1988</b> &middot; international attorney</span>
\t\t\t\t<span><b>Wall Street 1994</b> &middot; Prudential Securities</span>
\t\t\t\t<span><b>CRD #46684</b> &middot; Adamson Brothers, 1998 to 2007</span>
\t\t\t\t<span><b>Record published</b> &middot; primary sources</span>
\t\t\t</div>
\t\t</div>
\t</section>

\t<section class="section section-raise">
\t\t<div class="container">
\t\t\t<div class="section-head reveal">
\t\t\t\t<span class="kicker">The organization of the practice</span>
\t\t\t\t<h2>Two pillars, one keystone</h2>
\t\t\t\t<p class="lead">Every engagement on this site stands on one of two pillars, and the work that matters most stands on both.</p>
\t\t\t</div>
\t\t\t<div class="pillar-grid reveal">
\t\t\t\t<div class="pillar">
\t\t\t\t\t<span class="pillar-num">Pillar I &middot; Since 1988</span>
\t\t\t\t\t<h3>The cross-border legal practice</h3>
\t\t\t\t\t<p>An international legal practice spanning corporate structuring, commercial arbitration, and governance counsel, co-counseling with U.S.-admitted, European, and other cross-border attorneys so that every jurisdiction a matter touches has admitted counsel in its seat.</p>
\t\t\t\t\t<a class="more" href="/cross-border-practice/">The legal practice &rarr;</a>
\t\t\t\t</div>
\t\t\t\t<div class="pillar">
\t\t\t\t\t<span class="pillar-num">Pillar II &middot; Since 1994</span>
\t\t\t\t\t<h3>The capital markets history</h3>
\t\t\t\t\t<p>Three decades in the American capital markets: Senior Vice President of Investment Banking at Prudential Securities, founder of the SEC- and FINRA-registered broker-dealer Adamson Brothers, and today the listing advisory practice behind direct exchange listings and issuer-driven Regulation A+ offerings.</p>
\t\t\t\t\t<a class="more" href="/capital-markets-history/">The markets history &rarr;</a>
\t\t\t\t</div>
\t\t\t</div>
\t\t\t<div class="keystone-note reveal">
\t\t\t\t<b>The keystone:</b> a lawyer who has priced deals reads an offering differently; a market veteran who has drafted for foreign courts reads a cross-border structure differently. Clients get both readings at once, with U.S. legal advice always provided by U.S.-admitted co-counsel.
\t\t\t</div>
\t\t</div>
\t</section>

\t<section class="tagline">
\t\t<div class="container">
\t\t\t<p>One matter, several legal systems, one coordinated team. The law since 1988, the markets since 1994, organized into a single practice.</p>
\t\t</div>
\t</section>

\t<section class="section section-raise">
\t\t<div class="container">
\t\t\t<div class="section-head reveal">
\t\t\t\t<span class="kicker">Where the pillars meet</span>
\t\t\t\t<h2>What the practice covers</h2>
\t\t\t</div>
\t\t\t<div class="grid grid-3">
{cards}
\t\t\t</div>
\t\t</div>
\t</section>

\t<section class="section">
\t\t<div class="container">
\t\t\t<div class="section-head reveal">
\t\t\t\t<span class="kicker">The atlas</span>
\t\t\t\t<h2>Where the practice operates</h2>
\t\t\t</div>
\t\t\t<div class="atlas-list">
{atlas}
\t\t\t</div>
\t\t</div>
\t</section>

\t<section class="section section-raise">
\t\t<div class="container">
\t\t\t<div class="section-head reveal">
\t\t\t\t<span class="kicker">Four decades in four dates</span>
\t\t\t\t<h2>The history, at a glance</h2>
\t\t\t</div>
\t\t\t<div class="era-grid">
{eras}
\t\t\t</div>
\t\t\t<p class="reveal" style="margin-top:48px;"><a class="btn btn-ghost" href="/capital-markets-history/">Read the full capital markets history</a></p>
\t\t</div>
\t</section>

\t<section class="section">
\t\t<div class="container">
\t\t\t<div class="section-head reveal">
\t\t\t\t<span class="kicker">The direct exchange concept</span>
\t\t\t\t<h2>Going public without an IPO</h2>
\t\t\t\t<p class="lead">A direct exchange listing takes a company onto a national exchange by registering existing shares for public trading: the market sets the price, existing shareholders gain liquidity, and the company avoids underwriting discounts and dilution. The listing is issuer-directed from start to finish, and for cross-border issuers it is frequently the decisive path into the U.S. markets. It follows three disciplined phases.</p>
\t\t\t</div>
\t\t\t<div class="grid grid-3">
{steps}
\t\t\t</div>
\t\t\t<p class="reveal" style="margin-top:48px;"><a class="btn btn-ghost" href="/direct-exchange-listings/">How direct listings work</a></p>
\t\t</div>
\t</section>

\t<section class="section section-raise">
\t\t<div class="container">
\t\t\t<div class="section-head reveal">
\t\t\t\t<span class="kicker">The principal</span>
\t\t\t\t<h2>Andy Altahawi</h2>
\t\t\t</div>
\t\t\t<div class="principal reveal">
\t\t\t\t<figure>
\t\t\t\t\t<img src="/img/gallery/andy-altahawi-boardroom-portrait.jpg" alt="Andy Altahawi, international attorney and capital markets veteran" loading="lazy" width="760" height="1013">
\t\t\t\t\t<figcaption>Andy Altahawi</figcaption>
\t\t\t\t</figure>
\t\t\t\t<div>
\t\t\t\t\t<p class="lead">International attorney admitted to the Egyptian Bar in 1988, with a law degree from Cairo University (1986) and a Ph.D. in Finance from the University of Szeged. Senior Vice President of Investment Banking at Prudential Securities from 1994 to 1998; founder of the SEC- and FINRA-registered broker-dealer Adamson Brothers, which operated from 1998 to 2007 before its transition to the advisory practice he leads today.</p>
\t\t\t\t\t<div class="hero-actions">
\t\t\t\t\t\t<a class="btn btn-ghost" href="/about/">Full profile</a>
\t\t\t\t\t\t<a class="btn btn-ghost" href="/gallery/">Photo gallery</a>
\t\t\t\t\t</div>
\t\t\t\t</div>
\t\t\t</div>
\t\t</div>
\t</section>

\t<section class="section quote-band">
\t\t<div class="container reveal">
\t\t\t<span class="kicker">Transparency</span>
\t\t\t<blockquote>&ldquo;Anyone evaluating an advisor should be able to see the record, from the primary sources, in one place.&rdquo;</blockquote>
\t\t\t<p>Throughout its operation as a FINRA-registered broker-dealer, Adamson Brothers was never the subject of a customer complaint or a regulatory citation from FINRA or the NASD: a clean record across a decade of multi-office trading, market making, and corporate finance. Mr. Altahawi's own registered career from 1994 was likewise free of customer complaints.</p>
\t\t\t<p>Mr. Altahawi publishes his professional and regulatory record, with primary-source documents, on his official website.</p>
\t\t\t<a class="btn btn-ghost" href="/record/">Record &amp; regulatory history</a>
\t\t</div>
\t</section>

\t<section class="cta-band section-raise">
\t\t<div class="container reveal">
\t\t\t<span class="kicker">Start the conversation</span>
\t\t\t<h2>A matter that crosses borders?</h2>
\t\t\t<p class="lead">Consultations are confidential and without obligation, by email, WhatsApp, or the contact form. Attorneys and firms seeking cross-border co-counsel are equally welcome.</p>
\t\t\t<div class="hero-actions">
\t\t\t\t<a class="btn btn-primary" href="/contact/">Contact Andy Altahawi</a>
\t\t\t\t<a class="btn btn-ghost" href="{WA}" target="_blank" rel="noopener">WhatsApp +1 949-529-2500</a>
\t\t\t</div>
\t\t</div>
\t</section>'''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
\t{head("", HOME_TITLE, HOME_DESC, None)}
</head>
<body>
\t{nav("")}
\t<main id="main">
{body}
\t</main>
\t{FOOTER}
</body>
</html>
'''


def write(path, text):
    full = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    io.open(full, "w", encoding="utf-8", newline="\n").write(text)
    print("wrote", path)


def sitemap_xml():
    slugs = ["", "about", "cross-border-practice", "capital-markets-history",
             "direct-exchange-listings", "regulation-a-plus", "record",
             "record/longfin-statement", "sec-comments", "gallery", "contact", "sitemap"]
    today = datetime.date.today().isoformat()
    urls = "\n".join(
        f"\t<url><loc>{DOMAIN}/{s + '/' if s else ''}</loc><lastmod>{today}</lastmod></url>" for s in slugs)
    return f'''<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
{urls}
</urlset>
'''


def main():
    write("index.html", home_page())
    for slug in ["about", "cross-border-practice", "capital-markets-history",
                 "direct-exchange-listings", "regulation-a-plus", "record",
                 "record/longfin-statement", "sec-comments"]:
        write(os.path.join(*slug.split("/"), "index.html"), article_page(slug))
    write(os.path.join("gallery", "index.html"), gallery_page())
    write(os.path.join("contact", "index.html"), contact_page())
    write(os.path.join("sitemap", "index.html"), sitemap_page())
    write("404.html", notfound_page())
    xml = sitemap_xml()
    write("sitemap.xml", xml)
    write("wp-sitemap.xml", xml)  # WordPress's old sitemap URL keeps resolving
    write("robots.txt", f"User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n")


if __name__ == "__main__":
    main()
