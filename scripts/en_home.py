"""English homepage body (served at /en/). Same structure as the Hebrew home; English copy only.

Services link to the Hebrew service pages until the English service pages exist.
"""
import html

SERVICES_EN = [
    ("Google Ads", "Google Ads management", "Account structure, search terms and Performance Max, aimed at customers rather than cheap leads. Sales data goes back to Google so bidding learns what closes."),
    ("GA4 and tracking", "GA4 and tracking", "GA4 and Google Tag Manager set up correctly: forms, calls, WhatsApp clicks and Consent Mode, so the numbers in GA4 and Google Ads agree."),
    ("Attribution and CRM", "Attribution and CRM", "Keep each lead's source in your CRM, send closed deals back to Google Ads and Meta, and get one report that ties marketing to revenue."),
    ("SEO", "Long-tail SEO", "Technical fixes and pages that answer specific buyer questions, with purchase intent."),
    ("Programmatic SEO", "Programmatic SEO", "Thousands of pages built from real data, released in controlled waves so Google does not treat them as spam. The case study below is the proof."),
    ("CRO", "Conversion optimization", "Where people drop off and why. Funnel analysis, forms and landing pages, with every change tested against numbers, not feelings."),
    ("LLM visibility", "LLM visibility", "Buyers ask AI models like ChatGPT, Gemini and Perplexity before they search. We check what they say about your business and fix it."),
]


def body(wa_link):
    wa = wa_link("Hi Moran, I came from the website and would like to hear more")
    svc_rows = "".join(
        f'<a class="svc-row rv" href="/en/services/"><span class="svc-num">{i:02d}</span>'
        f'<span class="svc-body"><span class="svc-name">{html.escape(short)}</span>'
        f'<span class="svc-desc">{html.escape(desc)}</span></span>'
        f'<span class="svc-arrow" aria-hidden="true">→</span></a>'
        for i, (short, _title, desc) in enumerate(SERVICES_EN, 1)
    )
    tools = ["Google Ads", "GA4", "Google Tag Manager", "BigQuery", "Looker Studio", "HubSpot", "Salesforce", "Meta Ads", "Search Console", "Microsoft Clarity", "Claude", "MCP"]
    marquee = "".join(f"<li>{t}</li>" for t in tools)
    return f"""
<section class="hero">
  <div class="hero-glow" aria-hidden="true"></div>
  <div class="wrap hero-in">
    <div class="hero-copy">
      <p class="eyebrow">Growth · Data · Performance</p>
      <h1>Know which campaign <em>actually</em> brings in customers.</h1>
      <p class="lead">I connect Google Ads, GA4, your CRM and your website into one picture, so every shekel of ad spend goes to what makes money, not just leads.</p>
      <div class="hero-cta">
        <a class="btn" href="{wa}" rel="nofollow">Book a short call</a>
        <a class="btn btn-ghost" href="#services">What I do</a>
      </div>
    </div>
    <div class="hero-visual" aria-hidden="true">
      <svg viewBox="0 0 420 360" class="flow" role="img" aria-label="Data sources flow into one warehouse and then into a revenue report">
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
        <text x="260" y="162" text-anchor="middle" font-family="Secular One, sans-serif" font-size="16" fill="#141414">Warehouse</text>
        <text x="260" y="186" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" fill="#141414">one source</text>
        <path d="M320 170 L356 170" stroke="#141414" stroke-width="2.5"/>
        <rect x="358" y="140" width="60" height="60" fill="#141414"/>
        <text x="388" y="178" text-anchor="middle" font-family="Secular One, sans-serif" font-size="22" fill="#ffd23f">$</text>
        <text x="260" y="236" text-anchor="middle" font-family="IBM Plex Mono, monospace" font-size="11" fill="#5a5a5a">revenue by channel</text>
      </svg>
    </div>
  </div>
  <div class="wrap">
    <ul class="proof">
      <li><strong>10+</strong> years across marketing, product and data</li>
      <li><strong>$1,000+</strong> monthly ad budget, where working together makes sense</li>
    </ul>
  </div>
</section>
<section class="marquee" aria-label="Tools I work with"><ul>{marquee}{marquee}</ul></section>
<section class="wrap block" id="services">
  <div class="sec-head rv"><p class="eyebrow">Services</p><h2>What I do</h2></div>
  <div class="svc-list">{svc_rows}</div>
</section>
<section class="case">
  <div class="wrap case-in rv">
    <div class="case-copy">
      <p class="eyebrow light">Case study</p>
      <h2>Two data sites built from scratch with AI, both ranking on Google</h2>
      <p>How I turned public datasets into tens of thousands of pages that Google indexes: demand research through MCP, scripts Claude wrote, and a static site with no server.</p>
    </div>
    <dl class="stats">
      <div><dt>350K+</dt><dd>records on fccid.info</dd></div>
      <div><dt>70K+</dt><dd>pages on 510kdb.com</dd></div>
      <div><dt>&lt;1 min</dt><dd>to rebuild the whole site</dd></div>
      <div><dt>$0</dt><dd>monthly hosting for 510kdb</dd></div>
    </dl>
  </div>
</section>
<section class="wrap block">
  <div class="sec-head rv"><p class="eyebrow">Process</p><h2>How it works</h2></div>
  <ol class="step-list">
    <li class="rv"><strong>Audit</strong><span>We look at the accounts together: what is measured, what is not, and where the numbers stop agreeing.</span></li>
    <li class="rv"><strong>Fix tracking</strong><span>Correct conversions in Google Ads and GA4, the CRM connection, and each lead followed until it becomes a customer.</span></li>
    <li class="rv"><strong>Optimize</strong><span>Budget moves to the campaigns that bring customers. Landing pages get improved and every change is measured.</span></li>
  </ol>
</section>
<div class="wrap">
  <section class="cta-box rv">
    <h2>Want me to look at your account?</h2>
    <p>A short call on WhatsApp, no commitment. I will tell you what I would check first and where I think the money is leaking.</p>
    <a class="btn" href="{wa}" rel="nofollow">Message me on WhatsApp</a>
  </section>
</div>
"""
