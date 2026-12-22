#!/usr/bin/env python3
"""Static site generator for growthwithmoran.com.

Content lives in content/ as Markdown files with a small front matter block.
Output goes to docs/ (served by GitHub Pages).

  python3 scripts/build.py

Adding a long-tail article = drop a new .md file in content/guides/ and rebuild.
Optional: put a public contact email in contact_email.txt (one line) to show it on the site.
"""
import html
import json
import re
import shutil
from datetime import date
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
OUT = ROOT / "docs"
STATIC = ROOT / "static"
_email_file = ROOT / "contact_email.txt"

SITE = {
    "name": "Growth With Moran",
    "url": "https://growthwithmoran.com",
    "phone_wa": "972547558358",
    "phone_display": "054-7558358",
    "email": _email_file.read_text().strip() if _email_file.exists() else "",
    "tagline": "צמיחה שמבוססת על דאטה: Google Ads, אנליטיקס, SEO ו-CRO",
}


def wa_link(text="היי מורן, הגעתי מהאתר ואשמח לשמוע פרטים"):
    return f"https://wa.me/{SITE['phone_wa']}?text={quote(text)}"


# ---------------------------------------------------------------- markdown
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', s)
    return s


def md_to_html(text):
    out, para, lst, lst_type = [], [], [], None
    toc = []

    def flush():
        nonlocal para, lst, lst_type
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para = []
        if lst:
            out.append(f"<{lst_type}>" + "".join(f"<li>{inline(i)}</li>" for i in lst) + f"</{lst_type}>")
            lst, lst_type = [], None

    code, table = None, []

    def flush_table():
        nonlocal table
        if table:
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in table if not re.match(r"^\s*\|?[\s:|-]+\|?\s*$", r)]
            head, *rest = rows
            out.append('<div class="table-wrap"><table><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
                       + "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rest) + "</tbody></table></div>")
            table = []

    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("```"):
            if code is None:
                flush(); flush_table()
                code = []
            else:
                out.append('<pre dir="ltr"><code>' + html.escape("\n".join(code)) + "</code></pre>")
                code = None
            continue
        if code is not None:
            code.append(raw)
            continue
        if line.lstrip().startswith("|"):
            flush()
            table.append(line)
            continue
        flush_table()
        if not line.strip():
            flush()
            continue
        m = re.match(r"^(#{2,4})\s+(.*)", line)
        if m:
            flush()
            level = len(m.group(1))
            title = m.group(2).strip()
            anchor = f"s{len(out) + 1}"
            if level == 2:
                toc.append((anchor, title))
            out.append(f'<h{level} id="{anchor}">{inline(title)}</h{level}>')
            continue
        m = re.match(r"^\s*[-*]\s+(.*)", line)
        if m:
            if para or lst_type not in (None, "ul"):
                flush()
            lst_type = "ul"
            lst.append(m.group(1))
            continue
        m = re.match(r"^\s*\d+[.)]\s+(.*)", line)
        if m:
            if para or lst_type not in (None, "ol"):
                flush()
            lst_type = "ol"
            lst.append(m.group(1))
            continue
        if line.startswith(">"):
            flush()
            out.append("<blockquote>" + inline(line.lstrip("> ")) + "</blockquote>")
            continue
        if lst:
            flush()
        para.append(line.strip())
    flush()
    flush_table()
    return "\n".join(out), toc


def load(folder):
    items = []
    for f in sorted((CONTENT / folder).glob("*.md")):
        raw = f.read_text(encoding="utf-8")
        meta, body = {}, raw
        if raw.startswith("---"):
            _, fm, body = raw.split("---", 2)
            for line in fm.strip().splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
        meta.setdefault("slug", f.stem)
        meta["body_html"], meta["toc"] = md_to_html(body)
        meta["words"] = len(re.findall(r"\w+", body))
        items.append(meta)
    return items


# ---------------------------------------------------------------- layout
CSS_VERSION = "6"

# Google tag on every page. AW-979361646 is the Google Ads tag; in Google it also
# sends to the GA4 property "growth with moran" (the /leads/ page has been reporting
# to GA4 through it alone), so this one tag feeds both. Do NOT add a separate GA4
# config for the same property, or page views count twice.
GOOGLE_TAG_ID = "AW-979361646"
GOOGLE_TAG = (
    f'<script async src="https://www.googletagmanager.com/gtag/js?id={GOOGLE_TAG_ID}"></script>\n'
    "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
    f"gtag('js',new Date());gtag('config','{GOOGLE_TAG_ID}',{{allow_enhanced_conversions:true}});</script>"
)
# WhatsApp clicks anywhere on the site -> event whatsapp_click (with the page it came from).
WA_CLICK_JS = (
    "document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*=\"wa.me\"]');"
    "if(a){try{gtag('event','whatsapp_click',{page_path:location.pathname,link_location:a.className||'link'})}catch(x){}}});"
)
HREFLANG_HE = '<link rel="alternate" hreflang="he" href="https://growthwithmoran.com/"><link rel="alternate" hreflang="en" href="https://growthwithmoran.com/en/">'
LABELS = {
    "he": {"dir": "rtl", "locale": "he_IL", "nav": "ניווט ראשי", "services": "שירותים", "guides": "מדריכים", "about": "מי אני",
           "contact": "צור קשר", "contact_h": "יצירת קשר", "wa": "וואטסאפ", "wa_text": "היי מורן, הגעתי מהאתר ואשמח לשמוע פרטים",
           "p_services": "/services/", "p_guides": "/guides/", "p_about": "/about/", "p_contact": "/contact/",
           "alt_home": "/en/", "alt_lang": "en", "alt_name": "EN", "guides_link": '<a href="/guides/">מדריכים</a>', "home": "ראשי", "home_href": "/"},
    "en": {"dir": "ltr", "locale": "en_US", "nav": "Main navigation", "services": "Services", "guides": "Guides", "about": "About",
           "contact": "Contact", "contact_h": "Get in touch", "wa": "WhatsApp", "wa_text": "Hi Moran, I came from the website and would like to hear more",
           "p_services": "/en/services/", "p_about": "/en/about/", "p_contact": "/en/contact/",
           "alt_home": "/", "alt_lang": "he", "alt_name": "עברית", "guides_link": "", "footer_services": "", "home": "Home", "home_href": "/en/"},
}
FOOTER_SERVICES = ""


def contact_links():
    links = f'<a href="{wa_link()}" rel="nofollow">וואטסאפ: {SITE["phone_display"]}</a>'
    if SITE["email"]:
        links += f'<a href="mailto:{SITE["email"]}">{SITE["email"]}</a>'
    return links


def page(*, path, title, description, body, schema=None, crumbs=None, extra_head="", lang="he"):
    canonical = SITE["url"] + path
    T = LABELS[lang]
    crumbs_html = ""
    if crumbs:
        parts = [f'<a href="{T["home_href"]}">{T["home"]}</a>'] + [
            (f'<a href="{u}">{html.escape(t)}</a>' if u else f"<span>{html.escape(t)}</span>") for t, u in crumbs
        ]
        crumbs_html = '<nav class="crumbs" aria-label="פירורי לחם">' + " / ".join(parts) + "</nav>"
        bl = {
            "@context": "https://schema.org",
            "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": 1, "name": T["home"], "item": SITE["url"] + T["home_href"]}]
            + [
                {"@type": "ListItem", "position": i + 2, "name": t, **({"item": SITE["url"] + u} if u else {})}
                for i, (t, u) in enumerate(crumbs)
            ],
        }
        schema = (schema or []) + [bl]
    schema_html = "".join(
        f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in (schema or [])
    )
    full_title = title if SITE["name"] in title else f"{title} | {SITE['name']}"
    return f"""<!doctype html>
<html lang="{lang}" dir="{T['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(description)}">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:locale" content="{T['locale']}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(description)}">
<meta property="og:url" content="{canonical}">
<meta property="og:site_name" content="{SITE['name']}">
<meta name="theme-color" content="#ffd23f">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Secular+One&family=Assistant:wght@300;400;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/style.css?v={CSS_VERSION}">
{GOOGLE_TAG}
{schema_html}{extra_head}
</head>
<body>
<header class="top">
  <div class="wrap top-in">
    <a class="logo" href="/"><i class="mk" aria-hidden="true"></i>Growth With Moran</a>
    <nav class="menu" aria-label="{T['nav']}">
      <a href="{T['p_services']}">{T['services']}</a>
      {T['guides_link']}
      <a href="{T['p_about']}">{T['about']}</a>
      <a href="{T['p_contact']}">{T['contact']}</a>
    </nav>
    <a class="btn btn-sm" href="{wa_link(T['wa_text'])}" rel="nofollow">{T['wa']}</a>
    <a class="lang" href="{T['alt_home']}" hreflang="{T['alt_lang']}">{T['alt_name']}</a>
  </div>
</header>
<main>
{('<div class="wrap">' + crumbs_html + '</div>') if crumbs_html else ''}
{body}
</main>
<footer class="foot">
  <div class="wrap foot-in">
    <div>
      <div class="logo"><i class="mk" aria-hidden="true"></i>Growth With Moran</div>
      <p>{SITE['tagline']}</p>
    </div>
    <div>
      <strong>{T['services']}</strong>
      {FOOTER_SERVICES if lang == 'he' else T['footer_services']}
    </div>
    <div>
      <strong>{T['contact_h']}</strong>
      {contact_links()}
    </div>
  </div>
  <div class="wrap copy">© {date.today().year} Growth With Moran</div>
</footer>
<a class="wa-float" href="{wa_link()}" rel="nofollow" aria-label="שליחת הודעה בוואטסאפ">
<svg viewBox="0 0 32 32" width="28" height="28" aria-hidden="true"><path fill="#fff" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.7c-2 0-4-.6-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.7 10.7 0 1 1 16 26.7zm5.9-8c-.3-.2-1.9-1-2.2-1-.3-.1-.5-.2-.7.1l-1 1.2c-.2.2-.4.3-.7.1a8.8 8.8 0 0 1-4.4-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.4-1.2 1.2-1.2 2.8s1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.7 5 2.1.9 3 1 4 .8.7-.1 1.9-.8 2.2-1.5.3-.8.3-1.4.2-1.5l-.6-.4z"/></svg>
</a>
<script>(function(){{var h=document.querySelector(".top");addEventListener("scroll",function(){{h&&h.classList.toggle("scrolled",scrollY>12)}},{{passive:true}});if(!("IntersectionObserver" in window))return;document.documentElement.classList.add("js");var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add("in");io.unobserve(e.target)}}}})}},{{rootMargin:"0px 0px -8% 0px"}});document.querySelectorAll(".rv").forEach(function(el){{io.observe(el)}})}})();</script>
<script>{WA_CLICK_JS}</script>
</body>
</html>
"""


def write(path, content):
    target = OUT / path.strip("/") / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def redirect(old_path, new_path):
    url = SITE["url"] + new_path
    target = OUT / old_path.strip("/") / "index.html"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(
        f'<!doctype html><html lang="he"><head><meta charset="utf-8"><title>מעביר…</title>'
        f'<link rel="canonical" href="{url}"><meta name="robots" content="noindex">'
        f'<meta http-equiv="refresh" content="0; url={new_path}"></head>'
        f'<body><a href="{new_path}">לעמוד החדש</a></body></html>',
        encoding="utf-8",
    )


def read_time(words):
    m = max(1, round(words / 150))
    return "דקת קריאה" if m == 1 else f"{m} דקות קריאה"


def guide_card(g):
    return (
        f'<a class="card rv" href="/guides/{g["slug"]}/"><span class="tag">{html.escape(g.get("kicker", "מדריך"))}</span>'
        f'<h3>{html.escape(g["title"])}</h3><p>{html.escape(g["description"])}</p></a>'
    )


def cta_box(text="רוצים שאסתכל על החשבון שלכם?"):
    return f"""<section class="cta-box rv">
  <h2>{html.escape(text)}</h2>
  <p>שיחה קצרה בוואטסאפ, בלי התחייבות. אגיד לכם מה הייתי בודק קודם ואיפה לדעתי הכסף הולך לאיבוד.</p>
  <a class="btn" href="{wa_link()}" rel="nofollow">לשלוח הודעה בוואטסאפ</a>
</section>"""


# ---------------------------------------------------------------- build
def build():
    global FOOTER_SERVICES
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for f in STATIC.iterdir():
        shutil.copy(f, OUT / f.name)

    services = sorted(load("services"), key=lambda s: int(s.get("order", 99)))
    guides = sorted(load("guides"), key=lambda g: g.get("date", ""), reverse=True)
    svc_by_slug = {s["slug"]: s for s in services}
    guides_by_slug = {g["slug"]: g for g in guides}

    FOOTER_SERVICES = "".join(f'<a href="/services/{s["slug"]}/">{html.escape(s["short"])}</a>' for s in services)
    urls = []
    today = date.today().isoformat()

    org = {
        "@context": "https://schema.org",
        "@type": "ProfessionalService",
        "name": SITE["name"],
        "url": SITE["url"] + "/",
        "telephone": "+972547558358",
        "areaServed": "IL",
        "inLanguage": "he",
        "knowsAbout": ["Google Ads", "GA4", "Google Tag Manager", "SEO", "CRO", "Attribution", "GEO"],
    }

    # ---- home
    svc_cards = "".join(
        f'<a class="card" href="/services/{s["slug"]}/"><span class="tag">{html.escape(s["short"])}</span>'
        f'<h3>{html.escape(s["title"])}</h3><p>{html.escape(s["description"])}</p></a>'
        for s in services
    )
    case = guides_by_slug.get("programmatic-seo-case-study")
    svc_list = "".join(
        f'<a class="svc-row rv" href="/services/{s["slug"]}/"><span class="svc-num">{i:02d}</span>'
        f'<span class="svc-body"><span class="svc-name">{html.escape(s["short"])}</span><span class="svc-desc">{html.escape(s["description"])}</span></span>'
        f'<span class="svc-arrow" aria-hidden="true">←</span></a>'
        for i, s in enumerate(services, 1)
    )
    tools = ["Google Ads", "GA4", "Google Tag Manager", "BigQuery", "Looker Studio", "HubSpot", "Salesforce", "Meta Ads", "Search Console", "Microsoft Clarity", "Claude", "MCP"]
    marquee = "".join(f"<li>{t}</li>" for t in tools)
    case_html = ""
    if case:
        case_html = f"""
<section class="case">
  <div class="wrap case-in rv">
    <div class="case-copy">
      <p class="eyebrow light">Case Study</p>
      <h2>שני אתרי דאטה שנבנו מאפס, עם AI, ועלו לגוגל</h2>
      <p>איך הפכתי מאגרי מידע ציבוריים לעשרות אלפי עמודים שגוגל מאנדקס: מחקר ביקוש דרך MCP, סקריפטים ש-Claude כתב, ואתר סטטי בלי שרת.</p>
      <a class="btn btn-light" href="/guides/{case['slug']}/">לקריאת ה-Case Study</a>
    </div>
    <dl class="stats">
      <div><dt>350K+</dt><dd>רשומות ב-fccid.info</dd></div>
      <div><dt>70K+</dt><dd>עמודים ב-510kdb.com</dd></div>
      <div><dt>&lt;1 דקה</dt><dd>לבנות את כל האתר מחדש</dd></div>
      <div><dt>$0</dt><dd>אחסון חודשי ל-510kdb</dd></div>
    </dl>
  </div>
</section>"""
    home = f"""
<section class="hero">
  <div class="hero-glow" aria-hidden="true"></div>
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="eyebrow">Growth · Data · Performance</p>
      <h1>לדעת איזה קמפיין <em>באמת</em> מביא לקוחות.</h1>
      <p class="lead">אני מחבר את Google Ads, GA4, ה-CRM והאתר לתמונה אחת, כדי שכל שקל בפרסום ילך למה שמביא הכנסה, ולא רק לידים.</p>
      <div class="hero-cta">
        <a class="btn" href="{wa_link()}" rel="nofollow">לקבוע שיחה קצרה</a>
        <a class="btn btn-ghost" href="#services">מה אני עושה</a>
      </div>
    </div>
    <div class="hero-visual" aria-hidden="true">
      <svg viewBox="0 0 420 360" class="flow" role="img" aria-label="מקורות דאטה זורמים לאחסון אחד ומשם לדוח">
        <g font-family="IBM Plex Mono, monospace" font-size="12" fill="#141414">
          <rect x="0" y="16" width="120" height="42" fill="#fff" stroke="#141414" stroke-width="2.5"/><text x="60" y="42" text-anchor="middle">Google Ads</text>
          <rect x="0" y="80" width="120" height="42" fill="#fff" stroke="#141414" stroke-width="2.5"/><text x="60" y="106" text-anchor="middle">GA4</text>
          <rect x="0" y="144" width="120" height="42" fill="#fff" stroke="#141414" stroke-width="2.5"/><text x="60" y="170" text-anchor="middle">Search Console</text>
          <rect x="0" y="208" width="120" height="42" fill="#fff" stroke="#141414" stroke-width="2.5"/><text x="60" y="234" text-anchor="middle">CRM</text>
          <rect x="0" y="272" width="120" height="42" fill="#fff" stroke="#141414" stroke-width="2.5"/><text x="60" y="298" text-anchor="middle">Meta</text>
        </g>
        <g fill="none" stroke="#141414" stroke-width="2" stroke-dasharray="5 5">
          <path d="M120 37 C170 37 160 170 200 170"/><path d="M120 101 C170 101 170 170 200 170"/><path d="M120 165 L200 170"/><path d="M120 229 C170 229 170 170 200 170"/><path d="M120 293 C170 293 170 170 200 170"/>
        </g>
        <rect x="200" y="132" width="120" height="76" fill="#ffd23f" stroke="#141414" stroke-width="3"/>
        <text x="260" y="162" text-anchor="middle" font-family="Secular One, sans-serif" font-size="18" fill="#141414">מחסן דאטה</text>
        <text x="260" y="186" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" fill="#141414">מקור אמת אחד</text>
        <path d="M320 170 L356 170" stroke="#141414" stroke-width="2.5"/>
        <rect x="358" y="140" width="60" height="60" fill="#141414"/>
        <text x="388" y="178" text-anchor="middle" font-family="Secular One, sans-serif" font-size="22" fill="#ffd23f">₪</text>
        <text x="260" y="236" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" fill="#5a5a5a">הכנסה לפי ערוץ</text>
      </svg>
    </div>
  </div>
  <div class="wrap">
    <ul class="proof">
      <li><strong>10+</strong> שנים ב-Marketing, Product ו-Data</li>
      <li><strong>₪3,000+</strong> תקציב פרסום חודשי שממנו מתאים לעבוד יחד</li>
    </ul>
  </div>
</section>
<section class="marquee" aria-label="כלים שאני עובד איתם"><ul>{marquee}{marquee}</ul></section>
<section class="wrap block" id="services">
  <div class="sec-head rv"><p class="eyebrow">שירותים</p><h2>מה אני עושה</h2></div>
  <div class="svc-list">{svc_list}</div>
</section>
{case_html}
<section class="wrap block">
  <div class="sec-head rv"><p class="eyebrow">תהליך</p><h2>איך זה עובד</h2></div>
  <ol class="step-list">
    <li class="rv"><strong>אבחון</strong><span>מסתכלים יחד על החשבונות: מה נמדד, מה לא נמדד, ואיפה המספרים לא מסתדרים.</span></li>
    <li class="rv"><strong>תיקון מדידה</strong><span>המרות נכונות ב-Google Ads וב-GA4, חיבור ל-CRM, ומעקב אחרי ליד עד שהוא הופך ללקוח.</span></li>
    <li class="rv"><strong>אופטימיזציה</strong><span>מזיזים תקציב לקמפיינים שמביאים לקוחות, משפרים דפי נחיתה ומודדים כל שינוי.</span></li>
  </ol>
</section>
<section class="wrap block">
  <div class="sec-head rv"><div><p class="eyebrow">ידע</p><h2>מדריכים אחרונים</h2></div><a class="more" href="/guides/">לכל המדריכים ←</a></div>
  <div class="grid">{''.join(guide_card(g) for g in [x for x in guides if x['slug'] != 'programmatic-seo-case-study'][:6])}</div>
</section>
<div class="wrap">{cta_box()}</div>
"""
    write("/", page(path="/", extra_head=HREFLANG_HE, title=f"{SITE['name']} | ניהול Google Ads, אנליטיקס ו-SEO לעסקים",
                    description="ייעוץ וניהול Google Ads, הטמעת GA4 ו-GTM, Attribution, SEO ו-CRO לעסקים שמשקיעים בפרסום. לדעת איזה קמפיין מביא לקוחות ולא רק לידים.",
                    body=home, schema=[org]))
    import en_home
    write("/en/", page(path="/en/", lang="en", extra_head=HREFLANG_HE,
                       title=f"{SITE['name']} | Google Ads, analytics and SEO for businesses",
                       description="Google Ads management, GA4 and GTM tracking, attribution and CRM, SEO and conversion optimization. Know which campaign actually brings in customers.",
                       body=en_home.body(wa_link), schema=[org]))
    urls.append(("/en/", today))
    import en_pages
    en_pages.build(page=page, write=write, md_to_html=md_to_html, labels_en=LABELS["en"], urls=urls, today=today,
                   wa_link=wa_link, site=SITE, org_schema=org)
    urls.append(("/", today))

    # ---- services
    write("/services/", page(path="/services/", title="שירותים", description="ניהול Google Ads, הטמעת GA4, Attribution, SEO, CRO ונראות ב-AI. כל השירותים של Growth With Moran.",
                             body=f'<section class="wrap block"><h1>שירותים</h1><p class="lead">כל שירות מתחיל מאותה שאלה: מה באמת מביא לקוחות.</p><div class="grid">{svc_cards}</div></section><div class="wrap">{cta_box()}</div>',
                             crumbs=[("שירותים", None)]))
    urls.append(("/services/", today))
    for s in services:
        related = [g for g in guides if g.get("service") == s["slug"]]
        rel_html = ""
        if related:
            rel_html = f'<section class="block"><h2>מדריכים בנושא</h2><div class="grid">{"".join(guide_card(g) for g in related)}</div></section>'
        others = "".join(f'<a href="/services/{o["slug"]}/">{html.escape(o["short"])}</a>' for o in services if o is not s)
        body = f"""
<article class="wrap article">
  <h1>{html.escape(s['title'])}</h1>
  <p class="lead">{html.escape(s['description'])}</p>
  <div class="prose">{s['body_html']}</div>
  {cta_box(s.get('cta', 'רוצים לבדוק אם זה מתאים לכם?'))}
  {rel_html}
  <nav class="also"><strong>שירותים נוספים:</strong> {others}</nav>
</article>"""
        svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": s["title"], "description": s["description"],
                      "provider": {"@type": "ProfessionalService", "name": SITE["name"], "url": SITE["url"] + "/"}, "areaServed": "IL"}
        write(f"/services/{s['slug']}/", page(path=f"/services/{s['slug']}/", title=s.get("seo_title", s["title"]), description=s["description"],
                                              body=body, schema=[svc_schema], crumbs=[("שירותים", "/services/"), (s["short"], None)]))
        urls.append((f"/services/{s['slug']}/", today))

    # ---- guides
    groups = ""
    for s in services:
        gs = [g for g in guides if g.get("service") == s["slug"]]
        if gs:
            groups += f'<section class="block"><h2 id="{s["slug"]}">{html.escape(s["short"])}</h2><div class="grid">{"".join(guide_card(g) for g in gs)}</div></section>'
    write("/guides/", page(path="/guides/", title="מדריכים: Google Ads, GA4, Attribution ו-SEO", description="מדריכים מעשיים בעברית על מדידת המרות, Google Ads, GA4, Attribution, SEO ונראות ב-ChatGPT.",
                           body=f'<div class="wrap"><h1>מדריכים</h1><p class="lead">תשובות מעשיות לשאלות שאני שומע מבעלי עסקים ומנהלי שיווק.</p>{groups}</div>',
                           crumbs=[("מדריכים", None)]))
    urls.append(("/guides/", today))
    for g in guides:
        s = svc_by_slug.get(g.get("service"))
        rel = [guides_by_slug[x.strip()] for x in g.get("related", "").split(",") if x.strip() in guides_by_slug]
        rel += [x for x in guides if x is not g and x.get("service") == g.get("service") and x not in rel]
        rel += [x for x in guides if x is not g and x not in rel]
        rel = rel[:3]
        toc_html = ""
        if len(g["toc"]) >= 3:
            toc_html = '<nav class="toc"><strong>בעמוד הזה</strong><ol>' + "".join(f'<li><a href="#{a}">{html.escape(t)}</a></li>' for a, t in g["toc"]) + "</ol></nav>"
        svc_box = ""
        if s:
            svc_box = f'<aside class="svc-box"><strong>צריכים עזרה עם זה?</strong><p>{html.escape(s["description"])}</p><a href="/services/{s["slug"]}/">על שירות {html.escape(s["short"])}</a></aside>'
        updated = g.get("updated", g.get("date", today))
        body = f"""
<article class="wrap article">
  <p class="eyebrow">{html.escape(g.get('kicker', 'מדריך'))}</p>
  <h1>{html.escape(g['title'])}</h1>
  <p class="lead">{html.escape(g['description'])}</p>
  <p class="meta">מורן ויזל · עודכן <time datetime="{updated}">{updated}</time> · {read_time(g['words'])}</p>
  {toc_html}
  <div class="prose">{g['body_html']}</div>
  {svc_box}
  {cta_box()}
  <section class="block"><h2>עוד מדריכים</h2><div class="grid">{''.join(guide_card(r) for r in rel)}</div></section>
</article>"""
        art = {"@context": "https://schema.org", "@type": "Article", "headline": g["title"], "description": g["description"],
               "inLanguage": "he", "datePublished": g.get("date", today), "dateModified": updated,
               "author": {"@type": "Person", "name": "מורן ויזל", "url": SITE["url"] + "/about/"},
               "publisher": {"@type": "Organization", "name": SITE["name"]},
               "mainEntityOfPage": SITE["url"] + f"/guides/{g['slug']}/"}
        crumbs = [("מדריכים", "/guides/")] + ([(s["short"], f"/guides/#{s['slug']}")] if s else []) + [(g["title"], None)]
        write(f"/guides/{g['slug']}/", page(path=f"/guides/{g['slug']}/", title=g.get("seo_title", g["title"]), description=g["description"],
                                           body=body, schema=[art], crumbs=crumbs))
        urls.append((f"/guides/{g['slug']}/", updated))

    # ---- about / contact
    for p in load("pages"):
        path = f"/{p['slug']}/"
        body = f'<article class="wrap article"><h1>{html.escape(p["title"])}</h1><div class="prose">{p["body_html"]}</div>{cta_box()}</article>'
        if p["slug"] == "contact":
            mail_card = ""
            if SITE["email"]:
                mail_card = f'<a class="card" href="mailto:{SITE["email"]}"><span class="tag">מייל</span><h3>{SITE["email"]}</h3><p>לפניות מסודרות עם פרטים</p></a>'
            body = f"""<article class="wrap article"><h1>{html.escape(p['title'])}</h1><div class="prose">{p['body_html']}</div>
<div class="contact-grid">
  <a class="card" href="{wa_link()}" rel="nofollow"><span class="tag">הכי מהיר</span><h3>וואטסאפ</h3><p>{SITE['phone_display']}</p></a>
  {mail_card}
</div></article>"""
        write(path, page(path=path, title=p.get("seo_title", p["title"]), description=p["description"], body=body, crumbs=[(p["title"], None)]))
        urls.append((path, today))

    # ---- redirects from old SITE123 URLs
    # ---- Google Ads landing page (noindex, not in sitemap)
    import leads_page
    write(leads_page.PATH, page(path=leads_page.PATH, title=leads_page.TITLE, description=leads_page.DESCRIPTION,
                                body=leads_page.body(wa_link), extra_head=leads_page.EXTRA_HEAD))

    redirect("/מי-אני/", "/about/")
    redirect("/צרו-קשר/", "/contact/")

    # ---- 404, sitemap, robots, CNAME, llms.txt
    (OUT / "404.html").write_text(page(path="/404", title="העמוד לא נמצא", description="העמוד לא נמצא",
                                       body='<section class="wrap block"><h1>העמוד לא נמצא</h1><p class="lead">אולי תמצאו את מה שחיפשתם ב<a href="/guides/">מדריכים</a> או ב<a href="/services/">שירותים</a>.</p></section>'), encoding="utf-8")
    sm = ['<?xml version="1.0" encoding="UTF-8"?>', '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    sm += [f"<url><loc>{SITE['url']}{u}</loc><lastmod>{d}</lastmod></url>" for u, d in urls]
    sm.append("</urlset>")
    (OUT / "sitemap.xml").write_text("\n".join(sm), encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE['url']}/sitemap.xml\n", encoding="utf-8")
    (OUT / "CNAME").write_text("growthwithmoran.com\n", encoding="utf-8")
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    llms = [f"# {SITE['name']}", "", f"> {SITE['tagline']}. ייעוץ וניהול לעסקים בישראל.", "", "## שירותים"]
    llms += [f"- [{s['title']}]({SITE['url']}/services/{s['slug']}/): {s['description']}" for s in services]
    llms += ["", "## מדריכים"] + [f"- [{g['title']}]({SITE['url']}/guides/{g['slug']}/): {g['description']}" for g in guides]
    llms += ["", "## יצירת קשר", f"- וואטסאפ: +972-54-7558358"]
    (OUT / "llms.txt").write_text("\n".join(llms) + "\n", encoding="utf-8")
    print(f"built {len(urls)} pages: {len(services)} services, {len(guides)} guides")


if __name__ == "__main__":
    build()
