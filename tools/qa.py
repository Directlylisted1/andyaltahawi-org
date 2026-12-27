# QA: link integrity, SEO carry-over, dash policy, kept-content spot checks.
import io, os, re, glob

SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "site")
pages = glob.glob(os.path.join(SITE, "**", "index.html"), recursive=True) + [os.path.join(SITE, "404.html")]
errors = []

VERBATIM = {os.path.join(SITE, "record", "index.html"),
            os.path.join(SITE, "record", "longfin-statement", "index.html")}

for p in pages:
    html = io.open(p, encoding="utf-8").read()
    rel = os.path.relpath(p, SITE)
    # internal links and images resolve
    for m in re.findall(r'(?:href|src)="(/[^"]*)"', html):
        path = m.split("#")[0].split("?")[0]
        if not path or path == "/":
            continue
        fs = os.path.join(SITE, *path.strip("/").split("/"))
        if not (os.path.isfile(fs) or os.path.isfile(os.path.join(fs, "index.html"))):
            errors.append(f"{rel}: broken internal ref {m}")
    # no dead hrefs
    if re.search(r'href="#"(?! )', html) and "contact" not in rel:
        errors.append(f"{rel}: dead href #")
    # dash policy on visible text (entities included), skip verbatim pages
    if p not in VERBATIM:
        body = re.sub(r"<script.*?</script>", "", html, flags=re.S)
        body = re.sub(r"<[^>]+>", "", body)
        for bad in ["\u2014", "\u2013", "&mdash;", "&ndash;", "&#8212;", "&#8211;"]:
            if bad in body:
                i = body.find(bad)
                errors.append(f"{rel}: dash policy violation near: ...{body[max(0,i-40):i+40]!r}")
                break
        if re.search(r"\w - \w", body):
            m = re.search(r".{0,30}\w - \w.{0,30}", body)
            errors.append(f"{rel}: spaced hyphen as dash: {m.group(0)!r}")
    # SEO basics
    if "<title>" not in html: errors.append(f"{rel}: missing title")
    if 'name="description"' not in html: errors.append(f"{rel}: missing meta description")
    if 'rel="canonical"' not in html: errors.append(f"{rel}: missing canonical")
    for img in re.findall(r"<img [^>]*>", html):
        if "alt=" not in img:
            errors.append(f"{rel}: img without alt: {img[:70]}")

def must(path, *phrases):
    html = io.open(os.path.join(SITE, *path.split("/")), encoding="utf-8").read()
    for ph in phrases:
        if ph not in html:
            errors.append(f"{path}: MISSING kept content: {ph[:70]!r}")

# canonical carry-over
must("record/index.html", 'rel="canonical" href="https://andyaltahawi.com/record/"',
     "CRD&nbsp;#46684", "brokercheck.finra.org/firm/summary/46684")
must("record/longfin-statement/index.html",
     'rel="canonical" href="https://andyaltahawi.com/record/longfin-statement/"',
     "https://andyaltahawi.com/record/longfin-statement/")
# bio facts
must("about/index.html", "1986", "admitted to the Egyptian Bar in 1988", "University of Szeged",
     "Prudential Securities", "Series 3, 4, 6, 7, 24, 55, 63, 65, and 79",
     "never the subject of a customer complaint")
must("capital-markets-history/index.html", "Hardwick", "CRD #46684", "1998 to 2007")
# SEC comment letters: all four PDFs, button text identical
sec = io.open(os.path.join(SITE, "sec-comments", "index.html"), encoding="utf-8").read()
for pdf in ["S7-2026-20/s7202620-996359-3131006.pdf", "4-913/4913-997699-3142926.pdf",
            "S7-2026-25/s7202625-997759-3143107.pdf", "S7-2026-27/s7202627-1034939-3439347.pdf"]:
    if f"https://www.sec.gov/comments/{pdf}" not in sec:
        errors.append(f"sec-comments: missing PDF link {pdf}")
if len(re.findall(r'<a class="btn btn-primary"[^>]*>Read the Comment Letter \(PDF\)</a>', sec)) != 4:
    errors.append("sec-comments: expected exactly 4 'Read the Comment Letter (PDF)' buttons")
# issuer-directed language present where offerings are discussed
for pg in ["regulation-a-plus/index.html", "direct-exchange-listings/index.html", "index.html"]:
    html = io.open(os.path.join(SITE, *pg.split("/")), encoding="utf-8").read()
    if "issuer-driven" not in html and "issuer-directed" not in html:
        errors.append(f"{pg}: no issuer-driven/issuer-directed language")
# WhatsApp present on every page
for p in pages:
    if "wa.me/19495292500" not in io.open(p, encoding="utf-8").read():
        errors.append(f"{os.path.relpath(p, SITE)}: no WhatsApp link")
# gallery: all 15 photos
g = io.open(os.path.join(SITE, "gallery", "index.html"), encoding="utf-8").read()
n = len(re.findall(r'<img src="/img/gallery/', g))
if n != 15: errors.append(f"gallery: expected 15 photos, found {n}")
# sitemap.xml lists 12 urls
sm = io.open(os.path.join(SITE, "sitemap.xml"), encoding="utf-8").read()
if sm.count("<loc>") != 12: errors.append(f"sitemap.xml: expected 12 urls, found {sm.count('<loc>')}")

if errors:
    print("FAIL")
    for e in errors: print(" -", e)
    raise SystemExit(1)
print(f"QA OK: {len(pages)} pages checked")
