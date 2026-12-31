#!/usr/bin/env python3
"""growthwithmoran.com v2 builder.

pages/<lang>/<path>.html hold page bodies with a small comment header (title, description, nav).
This wraps them in the shared shell (head, header, footer) and writes to out/.
  python3 v2/build.py            -> out/ with site-root-relative links (for GitHub Pages)
  python3 v2/build.py --preview  -> out-preview/ with every link relative (for a private preview)
"""
import html as H
import re
import shutil
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "scripts"))
from build import md_to_html  # markdown converter only; layout here is new
CONTENT = HERE.parent / "content"
PREVIEW = "--preview" in sys.argv
OUT = HERE / ("out-preview" if PREVIEW else "out")
HE_HOME = "he/" if PREVIEW else ""  # preview opens in English, so the Hebrew home moves aside
WEB3FORMS_KEY = "4787cd2e-e46f-48c2-aabe-cf38d67b1ad3"  # public by design
FONTS = ("https://fonts.googleapis.com/css2?family=Bodoni+Moda:ital,opsz,wght@0,6..96,400..700;1,6..96,400..700"
         "&family=Frank+Ruhl+Libre:wght@300..700&family=IBM+Plex+Sans:wght@400;500;600"
         "&family=IBM+Plex+Sans+Hebrew:wght@400;500;600&display=swap")

T = {
    "en": dict(dir="ltr", nav=[("research", "Market research", "en/market-research/"), ("services", "Services", "en/services/"),
                               ("about", "About", "en/about/"), ("guides", "Guides", "en/guides/")],
               cta=("Contact", "en/contact/"), other=("עברית", ""), menu="Menu",
               form=dict(name="Name", email="Work email", company="Company or website", what="What are you trying to decide?",
                         send="Send", sending="Sending…", ok="Thanks. I'll reply soon, usually the same day.",
                         err="That didn't go through. WhatsApp works too: +972 54-755-8358."),
               foot=dict(work="Work", co="Company", lang="Language", line="Market research, go-to-market strategy and the execution that carries it out.")),
    "he": dict(dir="rtl", nav=[("research", "מחקר שוק", "market-research/"), ("services", "שירותים", "services/"),
                               ("about", "אודות", "about/"), ("guides", "מדריכים", "guides/")],
               cta=("צור קשר", "contact/"), other=("English", "en/"), menu="תפריט",
               form=dict(name="שם", email="מייל", company="חברה או אתר", what="מה צריך להחליט?",
                         send="שליחה", sending="שולח…", ok="תודה, אחזור בקרוב, בדרך כלל באותו יום.",
                         err="השליחה לא עברה. אפשר גם בוואטסאפ: 054-7558358."),
               foot=dict(work="עבודה", co="על", lang="שפה", line="מחקר שוק, אסטרטגיית כניסה לשוק והביצוע שמוציא אותה לפועל.")),
}

MARK_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.3">'
            '<ellipse cx="12" cy="12" rx="10.5" ry="8"/><ellipse cx="13" cy="11.5" rx="6.5" ry="4.8"/>'
            '<circle cx="14" cy="11" r="2.2" fill="#ff5b3d" stroke="none"/></svg>')


def form_html(t):
    f = t["form"]
    return (f'<form class="f rv" data-key="{WEB3FORMS_KEY}" data-sending="{f["sending"]}" data-ok="{f["ok"]}" data-err="{f["err"]}">'
            f'<label>{f["name"]}<input id="f-name" name="name" required autocomplete="name"></label>'
            f'<label>{f["email"]}<input id="f-email" name="email" type="email" required autocomplete="email"></label>'
            f'<label>{f["company"]}<input id="f-company" name="company" autocomplete="organization"></label>'
            f'<label>{f["what"]}<textarea id="f-what" name="message" required></textarea></label>'
            '<input type="checkbox" name="botcheck" hidden tabindex="-1">'
            f'<button class="btn" type="submit">{f["send"]} <span class="arw">→</span></button><p class="msg" role="status"></p></form>')


CLOSE = {
    "en": dict(h="Tell me the decision <em>in front of you.</em>", p="A few lines are enough: what the product does, which market you are in or want to enter, and what you need to decide. I usually reply the same day.",
               wa="Or WhatsApp: +972 54-755-8358", wat="Hi%20Moran%2C%20I%20found%20you%20on%20growthwithmoran.com"),
    "he": dict(h="ספרו לי על ההחלטה <em>שמולכם.</em>", p="מספיקות כמה שורות: מה המוצר עושה, באיזה שוק אתם או לאן רוצים להיכנס, ומה צריך להחליט. בדרך כלל אני עונה באותו יום.",
               wa="או בוואטסאפ: 054-7558358", wat="%D7%94%D7%99%D7%99%20%D7%9E%D7%95%D7%A8%D7%9F%2C%20%D7%94%D7%92%D7%A2%D7%AA%D7%99%20%D7%9E%D7%94%D7%90%D7%AA%D7%A8"),
}


def close_html(lang):
    c, t = CLOSE[lang], T[lang]
    return (f'<section class="close dark" id="contact"><canvas class="bg" data-terrain="close" aria-hidden="true"></canvas><div class="wrap"><div class="rv">'
            f'<h2>{c["h"]}</h2><p class="note">{c["p"]}</p><a class="wa" href="https://wa.me/972547558358?text={c["wat"]}">{c["wa"]} <span class="arw">→</span></a>'
            f'</div>{form_html(t)}</div></section>')


SITE_URL = "https://growthwithmoran.com"
GOOGLE_TAG_ID = "AW-979361646"  # Google Ads tag; also feeds GA4 "growth with moran". Do not add a second GA4 config.
GOOGLE_TAG = (f'<script async src="https://www.googletagmanager.com/gtag/js?id={GOOGLE_TAG_ID}"></script>\n'
              "<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}"
              f"gtag('js',new Date());gtag('config','{GOOGLE_TAG_ID}',{{allow_enhanced_conversions:true}});</script>")
WA_CLICK_JS = ("document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href*=\"wa.me\"]');"
               "if(a){try{gtag('event','whatsapp_click',{page_path:location.pathname,link_location:a.className||'link'})}catch(x){}}});")
# LinkedIn Insight Tag. Both IDs come from Campaign Manager (Analyze > Insight Tag / Conversion tracking); empty = off.
LINKEDIN_PARTNER_ID = ""
LINKEDIN_CONVERSION_ID = ""  # "Lead" conversion fired by site.js when the contact form is sent
LINKEDIN_TAG = ("" if not LINKEDIN_PARTNER_ID else
                f'<script>_linkedin_partner_id="{LINKEDIN_PARTNER_ID}";window._linkedin_data_partner_ids=window._linkedin_data_partner_ids||[];'
                "window._linkedin_data_partner_ids.push(_linkedin_partner_id);</script>"
                "<script>(function(l){if(!l){window.lintrk=function(a,b){window.lintrk.q.push([a,b])};window.lintrk.q=[]}"
                "var s=document.getElementsByTagName('script')[0],b=document.createElement('script');b.async=true;"
                "b.src='https://snap.licdn.com/li.lms-analytics/insight.min.js';s.parentNode.insertBefore(b,s)})(window.lintrk);</script>")
BUILT = []  # (url, lang) for the sitemap


def head_extra(lang, meta):
    if PREVIEW:
        return ""
    url = meta["_url"]
    full = f"{SITE_URL}/{url}" if url else SITE_URL + "/"
    out = [f'<link rel="canonical" href="{full}">', f'<meta property="og:title" content="{H.escape(meta["title"])}">',
           f'<meta property="og:description" content="{H.escape(meta["description"])}">', f'<meta property="og:url" content="{full}">',
           '<meta property="og:type" content="website">']
    if "alt" in meta:
        alt = meta["alt"]
        alt_full = f"{SITE_URL}/{alt}" if alt else SITE_URL + "/"
        other = "he" if lang == "en" else "en"
        out += [f'<link rel="alternate" hreflang="{lang}" href="{full}">', f'<link rel="alternate" hreflang="{other}" href="{alt_full}">']
    out.append(GOOGLE_TAG)
    if LINKEDIN_TAG:
        out.append(LINKEDIN_TAG)
    return "\n".join(out)


def shell(lang, meta, body, r):
    t = T[lang]
    nav = "".join(f'<a href="{r}{href}"{" aria-current=page" if meta.get("nav") == key else ""}>{label}</a>' for key, label, href in t["nav"])
    other_href = meta.get("alt", t["other"][1]) or HE_HOME
    home = "en/" if lang == "en" else HE_HOME
    idx = "index.html" if PREVIEW else ""
    fix = (lambda s: re.sub(r'href="((?:\.\./)*[^":#]*/)"', lambda m: f'href="{m.group(1)}{idx}"', s)) if PREVIEW else (lambda s: s)
    foot_links = "".join(f'<li><a href="{r}{h}">{l}</a></li>' for _, l, h in t["nav"])
    html = f"""<!DOCTYPE html>
<html lang="{lang}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{meta['title']}</title>
<meta name="claude:search" content="A preview of a consultant's website for market research and go-to-market strategy, with a deep green and coral design built around animated topographic contour lines, a scroll story from research to decision to execution, a list of questions, services and a contact form.">
<meta name="description" content="{meta['description']}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="{r}assets/site.css">
<link rel="icon" href="{r}assets/favicon.svg" type="image/svg+xml">
{head_extra(lang, meta)}
</head>
<body{f' data-li-conv="{LINKEDIN_CONVERSION_ID}"' if LINKEDIN_CONVERSION_ID and not PREVIEW else ''}>
<header class="hdr"><div class="wrap">
<a class="mark" href="{r}{home}">{MARK_SVG}Growth with Moran</a>
<button class="burger" aria-label="{t['menu']}" aria-expanded="false"><span></span><span></span></button>
<nav class="nav">{nav}<a class="lang" href="{r}{other_href}" hreflang="{'he' if lang == 'en' else 'en'}">{t['other'][0]}</a><a class="cta" href="{r}{t['cta'][1]}">{t['cta'][0]}</a></nav>
</div></header>
<main>
{body.replace('{close}', close_html(lang)).replace('{formonly}', form_html(t)).replace('{r}', r)}
</main>
<footer class="ftr"><div class="wrap">
<div><a class="mark" href="{r}{home}">{MARK_SVG}Growth with Moran</a><p>{t['foot']['line']}</p></div>
<div><h4>{t['foot']['work']}</h4><ul>{foot_links}</ul></div>
<div><h4>{t['cta'][0]}</h4><ul><li><a href="https://wa.me/972547558358">WhatsApp</a></li><li><a href="{r}{t['cta'][1]}">{t['cta'][0]}</a></li></ul></div>
<div><h4>{t['foot']['lang']}</h4><ul><li><a href="{r}en/">English</a></li><li><a href="{r}{HE_HOME}">עברית</a></li></ul></div>
<div class="base"><span>© 2026 Moran Wiesel</span><span>growthwithmoran.com</span></div>
</div></footer>
<script src="{r}assets/site.js"></script>
{"" if PREVIEW else "<script>" + WA_CLICK_JS + "</script>"}
</body>
</html>
"""
    return fix(html)


GLYPH = {"google-ads": 1, "seo": 2, "pseo": 3, "tracking": 4, "attribution": 5, "cro": 6, "geo": 7, "market-research": 8}
L = {
    "en": dict(svc_h="Research first. <em>Then the instruments.</em>", svc_p="Market research and go-to-market strategy lead. The execution tools follow the decision, each measured against customers, not clicks.",
               lead="Where it starts", more="Other instruments", talk="Talk it through", guides_h="Guides", read="min read",
               guides_p="Practical notes from the work: measurement, campaigns, search and conversion.",
               guides_note="The guides are written in Hebrew for now. English guides on market research and go-to-market are on the way.",
               svc_base="en/services/", research="en/market-research/", guide_base="guides/", toc="On this page"),
    "he": dict(svc_h="קודם מחקר. <em>אחר כך הכלים.</em>", svc_p="מחקר שוק ואסטרטגיית כניסה לשוק מובילים. כלי הביצוע באים אחרי ההחלטה, וכל אחד נמדד בלקוחות, לא בקליקים.",
               lead="מאיפה מתחילים", more="כלים נוספים", talk="לדבר על זה", guides_h="מדריכים", read="דקות קריאה",
               guides_p="הערות מעשיות מהעבודה: מדידה, קמפיינים, חיפוש והמרות.", guides_note="",
               svc_base="services/", research="market-research/", guide_base="guides/", toc="בעמוד הזה"),
}


def load(folder):
    items = []
    for f in sorted(folder.glob("*.md")):
        raw = f.read_text(encoding="utf-8")
        meta, body = {}, raw
        if raw.startswith("---"):
            _, fm, body = raw.split("---", 2)
            for line in fm.strip().splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
        meta["slug"] = f.stem
        meta["body"] = body
        meta["words"] = len(re.findall(r"\w+", body))
        items.append(meta)
    return items


def emit(lang, url, meta, body):
    url = Path(url)
    if PREVIEW and lang == "he" and str(url) == ".":
        url = Path("he")
    depth = len(url.parts)
    r = "../" * depth if PREVIEW else "/"
    meta = dict(meta, _url="" if str(url) == "." else str(url).strip("/") + "/")
    BUILT.append(meta["_url"])
    dest = OUT / url / "index.html"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(shell(lang, meta, body, r))
    print("built", dest.relative_to(OUT))


def services(lang):
    l = L[lang]
    items = sorted(load(CONTENT / ("en/services" if lang == "en" else "services")), key=lambda m: int(m.get("order", 9)))
    rows = []
    for m in items:
        href = l["research"] if m["slug"] == "market-research" else l["svc_base"] + m["slug"] + "/"
        first = m["slug"] == "market-research"
        tag = f'<span class="tag">{l["lead"]}</span><br>' if first else ""
        rows.append(f'<a class="rv{" first" if first else ""}" href="{{r}}{href}"><div>{tag}<h2>{H.escape(m.get("short", m["title"]))}</h2></div>'
                    f'<p>{H.escape(m["description"])}</p><canvas data-glyph="{GLYPH.get(m["slug"], 9)}"></canvas></a>')
    body = (f'<section class="ph pale"><div class="wrap"><h1>{l["svc_h"]}</h1><p class="lede rv">{l["svc_p"]}</p></div></section>'
            f'<section class="pale"><div class="wrap idx">{"".join(rows)}</div></section>{{close}}')
    emit(lang, l["svc_base"], dict(title=("Services" if lang == "en" else "שירותים") + " | Growth with Moran", description=l["svc_p"].replace("<em>", "").replace("</em>", ""), nav="services", alt="services/" if lang == "en" else "en/services/"), body)
    for m in items:
        if m["slug"] == "market-research":
            continue
        html_body, _ = md_to_html(m["body"])
        others = "".join(f'<a href="{{r}}{l["svc_base"]}{o["slug"]}/"><canvas data-glyph="{GLYPH.get(o["slug"], 9)}"></canvas><h3>{H.escape(o.get("short", o["title"]))}</h3></a>'
                         for o in items if o["slug"] not in (m["slug"], "market-research"))
        body = (f'<section class="ph dark"><canvas class="fig" data-terrain="figure" data-seed="{GLYPH.get(m["slug"], 3)}" data-labels="[]" aria-hidden="true"></canvas>'
                f'<div class="wrap"><h1>{H.escape(m["title"])}</h1><p class="lede rv">{H.escape(m["description"])}</p></div></section>'
                f'<section class="svc"><div class="wrap"><aside><canvas data-glyph="{GLYPH.get(m["slug"], 9)}"></canvas><p>{H.escape(m.get("cta", ""))}</p>'
                f'<a class="btn" href="#contact">{l["talk"]} <span class="arw">→</span></a></aside><div class="prose">{html_body}</div></div></section>'
                f'<section class="more"><div class="wrap"><h2>{l["more"]}</h2><div class="scroll">{others}</div></div></section>{{close}}')
        alt = ("services/" if lang == "en" else "en/services/") + m["slug"] + "/"
        emit(lang, l["svc_base"] + m["slug"] + "/", dict(title=m.get("seo_title", m["title"]), description=m["description"], nav="services", alt=alt), body)


def guides(lang):
    l = L[lang]
    items = load(CONTENT / ("guides" if lang == "he" else "en/guides"))
    if not items:
        return
    base = "guides/" if lang == "he" else "en/guides/"
    rows = "".join(f'<a class="rv" href="{{r}}{base}{m["slug"]}/"><div><h3>{H.escape(m["title"])}</h3>'
                   f'<p>{H.escape(m.get("description", ""))}</p></div><span>{max(2, round(m["words"] / 200))} {l["read"]}</span></a>' for m in items)
    body = (f'<section class="ph pale"><canvas class="fig" data-terrain="figure" data-seed="7" data-labels="[]" aria-hidden="true"></canvas><div class="wrap"><h1>{l["guides_h"]}</h1><p class="lede rv">{l["guides_p"]}</p></div></section>'
            f'<section><div class="wrap arch">{rows}</div></section>{{close}}')
    obase = "en/guides/" if lang == "he" else "guides/"
    other = {m["slug"] for m in load(CONTENT / ("en/guides" if lang == "he" else "guides"))}
    emit(lang, base, dict(title=l["guides_h"] + " | Growth with Moran", description=l["guides_p"], nav="guides", alt=obase), body)
    for m in items:
        html_body, toc = md_to_html(m["body"])
        toc_html = "".join(f'<a href="#{a}">{H.escape(t)}</a>' for a, t in toc)
        body = (f'<article class="post pale"><div class="wrap" style="display:block"><header><h1>{H.escape(m["title"])}</h1><p class="meta">{max(2, round(m["words"] / 200))} {l["read"]}</p></header></div>'
                f'<div class="wrap"><div class="prose">{html_body}</div><nav class="toc"><b>{l["toc"]}</b>{toc_html}</nav></div></article>{{close}}')
        meta = dict(title=m.get("seo_title", m["title"]), description=m.get("description", ""), nav="guides")
        if m["slug"] in other:
            meta["alt"] = f"{obase}{m['slug']}/"
        emit(lang, f"{base}{m['slug']}/", meta, body)

SECTOR_HE = {"Construction": "בנייה", "Civil Engineering": "הנדסה אזרחית", "Therapy": "טיפול ושיקום", "Physicians & Surgeons": "רופאים ומנתחים",
             "Personal Care & Home Health": "סיעוד ביתי וטיפול אישי", "Nursing": "אחיות", "Food Preparation & Service": "מזון והגשה",
             "Accounting": "הנהלת חשבונות", "Software Development": "פיתוח תוכנה", "Driving": "נהגים", "Retail": "קמעונאות",
             "Production & Manufacturing": "ייצור ותעשייה"}


def snapshot(lang="en"):
    import json
    he = lang == "he"
    nm = (lambda n: SECTOR_HE.get(n, n)) if he else (lambda n: n)
    d = json.load(open(HERE / "data" / "snapshot-sectors.json"))
    sec = {x["name"]: x for x in d["sectors"]}
    hi = {"Construction": "c", "Civil Engineering": "c", "Therapy": "h", "Physicians & Surgeons": "h", "Personal Care & Home Health": "h",
          "Nursing": "h", "Food Preparation & Service": "o", "Accounting": "o", "Software Development": "o", "Driving": "o", "Retail": "o", "Production & Manufacturing": "o"}
    W, Hh, L, R, T_, B = 920, 520, 58, 24, 20, 52
    x0, x1, y0, y1 = 55, 210, .62, 1.68
    X = lambda v: L + (v - x0) / (x1 - x0) * (W - L - R)
    Y = lambda v: T_ + (y1 - v) / (y1 - y0) * (Hh - T_ - B)
    g = [f'<rect x="{X(100):.0f}" y="{Y(y1):.0f}" width="{X(x1)-X(100):.0f}" height="{Y(1)-Y(y1):.0f}" fill="#ff5b3d" opacity=".07"/>',
         f'<text x="{X(x1)-8:.0f}" y="{Y(y1)+18:.0f}" text-anchor="end" font-size="13" fill="#4d6359">{"יותר ביקוש מ-2020, ומשרות נשארות פתוחות" if he else "More demand than 2020, and postings stay open"}</text>']
    for v in (60, 100, 150, 200):
        g.append(f'<line x1="{X(v):.0f}" x2="{X(v):.0f}" y1="{T_}" y2="{Hh-B}" stroke="#0d2a21" stroke-opacity="{.35 if v==100 else .08}"/><text x="{X(v):.0f}" y="{Hh-B+20}" text-anchor="middle" font-size="12" fill="#4d6359">{v}</text>')
    for v in (.7, 1.0, 1.3, 1.6):
        g.append(f'<line x1="{L}" x2="{W-R}" y1="{Y(v):.0f}" y2="{Y(v):.0f}" stroke="#0d2a21" stroke-opacity="{.35 if v==1 else .08}"/><text x="{L-8}" y="{Y(v)+4:.0f}" text-anchor="end" font-size="12" fill="#4d6359">{v:.1f}×</text>')
    g.append(f'<text x="{(L+W-R)/2:.0f}" y="{Hh-8}" text-anchor="middle" font-size="13" fill="#0d2a21">{"מודעות דרושים מול פברואר 2020 (=100)" if he else "Job postings vs. February 2020 (= 100)"}</text>')
    g.append(f'<text transform="translate(14 {(T_+Hh-B)/2:.0f}) rotate(-90)" text-anchor="middle" font-size="13" fill="#0d2a21">{"משרות פתוחות לכל משרה חדשה, מול 2020" if he else "Open postings per new posting, vs. 2020"}</text>')
    col = {"c": "#ff5b3d", "h": "#0d2a21", "o": "#6f8a7d"}
    off = {"Construction": (10, 4, "start"), "Civil Engineering": (10, -8, "start"), "Therapy": (-10, -8, "end"), "Physicians & Surgeons": (6, 24, "end"),
           "Personal Care & Home Health": (-10, -10, "end"), "Nursing": (10, 4, "start"), "Food Preparation & Service": (10, 4, "start"), "Accounting": (10, -6, "start"),
           "Software Development": (-10, 4, "end"), "Driving": (10, 4, "start"), "Retail": (-10, 4, "end"), "Production & Manufacturing": (10, 4, "start")}
    for x in d["sectors"]:
        k = hi.get(x["name"])
        cx, cy = X(min(x1, x["total"])), Y(max(y0, min(y1, x["stale"])))
        g.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{7 if k=="c" else 5.5 if k else 3.5}" fill="{col.get(k, "#0d2a21")}" fill-opacity="{1 if k else .18}"><title>{H.escape(nm(x["name"]))}: {x["total"]}, {x["stale"]}×</title></circle>')
        if k:
            dx, dy, a = off[x["name"]]
            g.append(f'<text x="{cx+dx:.1f}" y="{cy+dy:.1f}" text-anchor="{a}" font-size="{14 if k=="c" else 12.5}" font-weight="{600 if k=="c" else 400}" fill="{col[k]}">{H.escape(nm(x["name"]))}</text>')
    svg = f'<svg direction="ltr" viewBox="0 0 {W} {Hh}" role="img" aria-label="Scatter plot of 47 US job sectors: demand against how long postings stay open. Construction and civil engineering sit high on both.">{"".join(g)}</svg>'
    rows = ["Construction", "Civil Engineering", "Personal Care & Home Health", "Therapy", "Physicians & Surgeons", "Nursing", "Production & Manufacturing", "Software Development"]
    tbl = "".join(f'<tr class="{"hi" if hi[r]=="c" else ""}"><td>{H.escape(r)}</td><td class="n">{sec[r]["total"]:.0f}</td><td class="n">{sec[r]["yoy"]:+.1f}%</td><td class="n">{sec[r]["stale"]:.2f}×</td></tr>' for r in rows)
    search = [("construction staffing", 720, ""), ("how to hire construction workers", 390, "peaked at 2,400 in Sep 2026"), ("construction labor shortage", 260, ""),
              ("construction recruiting", 210, "top-of-page bids up to $72"), ("healthcare recruiting software", 40, ""), ("restaurant hiring software", 40, ""),
              ("manufacturing recruiting software", 20, ""), ("home care recruiting", 10, ""), ("trucking recruiting software", 10, "")]
    bars = "".join(f'<div class="bar{" c" if "construction" in k else ""}"><span>{H.escape(k)}</span><div class="tr"><i style="width:{v/720*100:.1f}%"></i></div><span class="val">{v:,}/mo</span></div>' for k, v, _ in search)
    c = sec["Construction"]; ce = sec["Civil Engineering"]
    if he:
        return snapshot_he(d, sec, svg, nm, hi)
    body = f"""
<section class="snap-h dark"><div class="wrap">
<span class="tag">Market snapshot · sample research, self-initiated · data as of {d['asof']}</span>
<h1>An AI recruiting product entering the US should start in <em>construction,</em> not healthcare.</h1>
<p class="lede">The question: an Israeli startup has an AI recruiting product that works for any employer. Which US industry should it enter first? This snapshot answers it from public data in the way a full engagement would, at a smaller scale.</p>
<div class="figs">
<div><b>{c['total']:.0f}</b><span>Construction job postings on Indeed, against 100 in February 2020. Civil engineering: {ce['total']:.0f}.</span></div>
<div><b class="c">{c['stale']:.1f}×</b><span>Open construction postings per new one, compared with 2020. Jobs are staying open longer.</span></div>
<div><b>720 vs 40</b><span>Monthly US searches for "construction staffing" against "healthcare recruiting software".</span></div>
</div></div></section>

<section class="sec pale"><div class="wrap">
<div class="head"><h2>Where hiring is <em>hardest</em></h2><p>Each dot is one of 47 job sectors that Indeed tracks. Right means more postings than before the pandemic. Up means postings are piling up faster than new ones arrive, a sign that roles are hard to fill. The top-right corner is where a hiring product feels the most pain to solve.</p></div>
<div class="plot rv">{svg}<p class="cap">Source: Indeed Hiring Lab job postings index by sector, 4-week averages to {d['asof']}. Vertical axis: total postings index divided by new postings index (both 100 in Feb 2020).</p></div>
<table class="tbl rv"><thead><tr><th>Sector</th><th class="n">Postings vs 2020</th><th class="n">Change in a year</th><th class="n">Open per new</th></tr></thead><tbody>{tbl}</tbody></table>
</div></section>

<section class="sec dark"><div class="wrap">
<div class="head"><h2>Healthcare has the pain, <em>and the crowd.</em></h2><p>Healthcare roles show the highest demand of all. That is exactly why funded, specialised AI recruiting players are already there. Construction shows almost the same pain with a thinner, earlier field.</p></div>
<div class="vs">
<div><span class="v">Healthcare</span><h3>Crowded and well funded</h3><ul>
<li><b>Vertical AI players with recent funding:</b> Take2 AI (healthcare recruiting agents), Carefam (outreach and credential screening), Vali Health and Zingage (home care workforce).</li>
<li><b>Incumbents moving down:</b> iCIMS launched a high-volume hiring product in March 2026.</li>
<li><b>Buying is slow:</b> hospital systems, credentialing and compliance lengthen the sale.</li></ul></div>
<div class="pick"><span class="v">Construction</span><h3>Real pain, earlier field</h3><ul>
<li><b>Specialists exist but are young:</b> Skillit (backed by contractors DPR and Suffolk), Propel People, TradeTalent, and VeroSkills, which sells to staffing firms.</li>
<li><b>The real competitor is the staffing agency.</b> Contractors fill craft roles through agencies, and pay their markup.</li>
<li><b>Buyers are reachable:</b> owners and operations heads of mid-size contractors, a concentrated, relationship-driven market.</li></ul></div>
</div>
<p class="src">Competitor list from company sites, press releases and public funding trackers, December 2026. Funding amounts were not verified and are left out.</p>
</div></section>

<section class="sec pale"><div class="wrap">
<div class="head"><h2>Buyers search for <em>people,</em> not software.</h2><p>Almost nobody in the US searches for "recruiting software" by industry. Contractors search for staffing and for how to hire. A product that positions against agency fees speaks their language, and the season matters: hiring questions spike before the fall.</p></div>
<div class="bars rv">{bars}</div>
<p class="src">Google Ads monthly search volume, United States, average of Dec 2025 to Nov 2026, via DataForSEO. "How to hire construction workers" averaged 390 but peaked at 2,400 in September 2026.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="head"><h2>Where I would <em>enter</em></h2><p>The recommendation, and what would make me change it.</p></div>
<div class="rec">
<div><h3>The decision</h3><ol>
<li><b>Segment:</b> mid-size commercial contractors hiring craft and skilled trades, not hospitals and not general SMBs.</li>
<li><b>Message:</b> fill trade roles faster than an agency, without the agency markup.</li>
<li><b>First tests:</b> search campaigns on staffing and hiring intent before the spring and fall hiring seasons; a partnership pilot with one staffing firm; 15 to 20 interviews with contractor operations heads.</li>
<li><b>Proof to collect:</b> days to fill a craft role, and cost per hire against the agency.</li></ol></div>
<div><h3>What would change it</h3><ol>
<li>Interviews show contractors are locked into agency relationships they won't replace.</li>
<li>The product's language support or SMS-first flow can't serve a field workforce.</li>
<li>Construction demand turns down in 2027. Postings are up {c['yoy']:+.1f}% in a year now, so this is worth watching monthly.</li></ol></div>
</div></div></section>

<section class="sec pale"><div class="wrap">
<div class="head"><h2>Limits of this snapshot</h2><p>What a full engagement would add.</p></div>
<div class="limits">
<p>The product is hypothetical and no company commissioned this. It shows the method and the kind of answer, not advice for a specific business.</p>
<p>The "open per new" ratio is a proxy for how hard roles are to fill. It does not measure time to fill directly, and it can also rise when employers leave old postings up.</p>
<p>Indeed sectors are job categories, not industries: "Construction" covers construction jobs wherever they are posted.</p>
<p>A full engagement would add the customer interviews, pricing and win-loss data from the company itself, and a sized list of target accounts.</p>
</div>
<p class="src">Sources: <a href="https://github.com/hiring-lab/job_postings_tracker">Indeed Hiring Lab job postings tracker</a> · <a href="https://hiringlab.indeed.com/2026/12/22/us-labor-market-snapshot-december-2026/">Indeed Hiring Lab, US Labor Market Snapshot, December 2026</a> · Google Ads search volume via DataForSEO · <a href="https://www.enr.com/articles/63275-suffolk-ventures-dpr-construction-invest-in-ai-enabled-skilled-labor-platform-skillit">ENR on Skillit</a> · <a href="https://www.prnewswire.com/news-releases/propel-people-launches-ai-assistants-to-help-construction-and-skilled-trade-employers-hire-faster-302646015.html">Propel People release</a> · <a href="https://newmarketpitch.com/blogs/news/ai-recruiting-list-deals">AI recruiting funding tracker</a></p>
</div></section>
{{close}}"""
    emit("en", "en/market-research/sample-ai-recruiting-us/", dict(
        title="Sample market snapshot: where should an AI recruiting product enter the US? | Moran Wiesel",
        description="A self-initiated sample of market research: which US industry an AI recruiting startup should enter first, from Indeed job postings, search demand and the competitive field.",
        nav="research", alt="market-research/sample-ai-recruiting-us/"), body)


from snapshot_he import snapshot_he_body


def snapshot_he(d, sec, svg, nm, hi):
    body = snapshot_he_body(d, sec, svg, nm, hi)
    emit("he", "market-research/sample-ai-recruiting-us/", dict(
        title="מחקר שוק לדוגמה: לאיזה ענף בארה\"ב מוצר גיוס מבוסס AI צריך להיכנס קודם? | מורן ויזל",
        description="מחקר שוק לדוגמה, ביוזמה שלי: באיזה ענף בארה\"ב סטארט-אפ ישראלי עם מוצר גיוס מבוסס AI צריך להתחיל, לפי מודעות דרושים, ביקוש בחיפוש ותמונת התחרות.",
        nav="research", alt="en/market-research/sample-ai-recruiting-us/"), body)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(HERE / "assets", OUT / "assets")
    for src in sorted((HERE / "pages").rglob("*.html")):
        lang = src.relative_to(HERE / "pages").parts[0]
        rel = src.relative_to(HERE / "pages" / lang)
        text = src.read_text()
        m = re.match(r"<!--(.*?)-->\s*", text, re.S)
        meta = {k.strip(): v.strip() for k, v in (l.split(":", 1) for l in m.group(1).strip().splitlines())}
        if rel.stem == "404":
            if not PREVIEW:
                meta["_url"] = "404.html"
                (OUT / "404.html").write_text(shell(lang, meta, text[m.end():], "/"))
            continue
        sub = rel.with_suffix("") if rel.stem != "index" else rel.parent
        body = text[m.end():]
        if lang == "he":
            body = body.replace('href="{r}"', 'href="{r}' + HE_HOME + '"')
        emit(lang, (Path("en") if lang == "en" else Path()) / sub, meta, body)
    snapshot()
    snapshot("he")
    for lang in ("en", "he"):
        services(lang)
        guides(lang)
    if not PREVIEW:
        # old market-research service URLs now live at /market-research/
        for old, new in (("services/market-research/", "market-research/"), ("en/services/market-research/", "en/market-research/")):
            (OUT / old).mkdir(parents=True, exist_ok=True)
            (OUT / old / "index.html").write_text(f'<!doctype html><html><head><meta charset="utf-8"><title>Moved</title><link rel="canonical" href="{SITE_URL}/{new}"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0; url=/{new}"></head><body><a href="/{new}">{SITE_URL}/{new}</a></body></html>')
        urls = sorted(set(BUILT))
        (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                         + "".join(f"<url><loc>{SITE_URL}/{u}</loc></url>\n" for u in urls) + "</urlset>\n")
    if PREVIEW and not (OUT / "index.html").exists():
        (OUT / "index.html").write_text('<!DOCTYPE html><meta charset="utf-8"><title>Growth with Moran</title><meta http-equiv="refresh" content="0;url=en/index.html"><a href="en/index.html">English</a>')


if __name__ == "__main__":
    main()
