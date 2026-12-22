"""English pages: services, about, contact, case-study summary, and the services index.

Content lives in content/en/. Guides stay in Hebrew for now and are not translated here.
"""
import html
from pathlib import Path

CONTENT_EN = Path(__file__).resolve().parent.parent / "content" / "en"


def _load(folder):
    items = []
    for f in sorted((CONTENT_EN / folder).glob("*.md")):
        raw = f.read_text(encoding="utf-8")
        meta, body = {}, raw
        if raw.startswith("---"):
            _, fm, body = raw.split("---", 2)
            for line in fm.strip().splitlines():
                if ":" in line:
                    k, v = line.split(":", 1)
                    meta[k.strip()] = v.strip()
        meta.setdefault("slug", f.stem)
        meta["body"] = body
        items.append(meta)
    return items


def build(*, page, write, md_to_html, labels_en, urls, today, wa_link, site, org_schema):
    services = sorted(_load("services"), key=lambda s: int(s.get("order", 99)))
    labels_en["footer_services"] = "".join(
        f'<a href="/en/services/{s["slug"]}/">{html.escape(s["short"])}</a>' for s in services
    )

    def cta(text):
        return (f'<section class="cta-box rv"><h2>{html.escape(text)}</h2>'
                f'<p>A short call on WhatsApp, no commitment.</p>'
                f'<a class="btn" href="{wa_link("Hi Moran, I came from the website and would like to hear more")}" rel="nofollow">Message me on WhatsApp</a></section>')

    # ---- services index
    rows = "".join(
        f'<a class="svc-row rv" href="/en/services/{s["slug"]}/"><span class="svc-num">{i:02d}</span>'
        f'<span class="svc-body"><span class="svc-name">{html.escape(s["short"])}</span>'
        f'<span class="svc-desc">{html.escape(s["description"])}</span></span>'
        f'<span class="svc-arrow" aria-hidden="true">→</span></a>'
        for i, s in enumerate(services, 1)
    )
    write("/en/services/", page(path="/en/services/", lang="en", extra_head="",
        title="Services", description="Google Ads, GA4 setup, attribution, SEO, CRO and LLM visibility. All services by Growth With Moran.",
        body=f'<div class="wrap block"><div class="sec-head"><p class="eyebrow">Services</p><h1>What I do</h1></div><div class="svc-list">{rows}</div></div>',
        crumbs=[("Services", None)]))
    urls.append(("/en/services/", today))

    # ---- each service
    for s in services:
        _, _, body_md = s["slug"], None, s["body"]
        body_html, _toc = md_to_html(body_md)
        body = f"""
<article class="wrap article">
  <h1>{html.escape(s['title'])}</h1>
  <p class="lead">{html.escape(s['description'])}</p>
  <div class="prose">{body_html}</div>
  {cta(s.get('cta', 'Want to see whether this fits you?'))}
</article>"""
        svc_schema = {"@context": "https://schema.org", "@type": "Service", "name": s["title"], "description": s["description"],
                      "provider": {"@type": "ProfessionalService", "name": site["name"], "url": site["url"] + "/en/"}, "areaServed": "IL"}
        write(f"/en/services/{s['slug']}/", page(path=f"/en/services/{s['slug']}/", lang="en", title=s.get("seo_title", s["title"]),
              description=s["description"], body=body, schema=[svc_schema],
              crumbs=[("Services", "/en/services/"), (s["short"], None)]))
        urls.append((f"/en/services/{s['slug']}/", today))

    # ---- about, contact, case study
    for slug, title, path in [("about", "About", "/en/about/"), ("contact", "Contact", "/en/contact/"),
                              ("case-study", "Case study", "/en/case-study/")]:
        raw = (CONTENT_EN / "pages" / f"{slug}.md").read_text(encoding="utf-8")
        _, fm, body_md = raw.split("---", 2)
        meta = {}
        for line in fm.strip().splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        body_html, _toc = md_to_html(body_md)
        body = f'<article class="wrap article"><h1>{html.escape(meta["title"])}</h1><div class="prose">{body_html}</div>'
        if slug != "contact":
            body += cta("Want me to look at your account?")
        else:
            body += f'<div class="wrap">{cta("Send me a message")}</div>'
        body += "</article>"
        write(path, page(path=path, lang="en", title=meta.get("seo_title", meta["title"]), description=meta["description"], body=body,
                         crumbs=[(title, None)]))
        urls.append((path, today))
