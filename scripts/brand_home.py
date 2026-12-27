"""Homepage bodies for the personal-brand direction (Hebrew and English).

Story: market research and opportunity first (stands on its own), then growth
direction, then execution as the tools. Same story as /leads/ (leads_page.py).
Do not add invented roles, numbers or results here.
"""
import html

CLIENTS = ["Level Access", "UserWay", "Revuze", "William Hill"]


def _cta(wa, title, text, button):
    return f"""<section class="cta-box rv">
  <h2>{html.escape(title)}</h2>
  <p>{html.escape(text)}</p>
  <a class="btn" href="{wa}" rel="nofollow">{html.escape(button)}</a>
</section>"""


def _worlds(items):
    return "".join(
        f'<a class="card rv" href="{href}"><span class="tag">{html.escape(tag)}</span>'
        f'<h3>{html.escape(title)}</h3><p>{html.escape(desc)}</p></a>'
        for tag, title, desc, href in items
    )


def he(wa_link, cta_box, case_html=""):
    worlds = _worlds([
        ("01", "מחקר שוק ותחרות", "איפה הביקוש, מי כבר שם, איזה פער פתוח. כולל שיחות עם לקוחות פוטנציאליים ועם אנשים בתחום. עומד בפני עצמו.", "#focus"),
        ("02", "כניסה לשוק ו-Go-to-Market", "לאן להיכנס, לאיזה לקוח, איך למצב את ההצעה ואילו ערוצים לבחון קודם. לסטארט-אפ עם מוצר, או לחברה שנכנסת לשוק חדש.", "/services/market-research/"),
        ("03", "ביצוע דיגיטלי, באותו מקום", "אותו אדם שחקר את השוק גם בונה ומריץ: SEO, Google Ads, אתרים ודפי נחיתה, תוכן ואוטומציה. ההחלטה והביצוע לא מתנתקים.", "/services/"),
        ("04", "מדידה", "אנליטיקה, GA4 ו-CRO. כל פעולה מחוברת לפגישות ולעסקאות, ומשנים כיוון לפי מה שהמספרים מראים.", "/services/"),
    ])
    clients = "".join(f"<span>{html.escape(c)}</span>" for c in CLIENTS)
    return f"""
<section class="hero hero-split">
  <div class="hero-glow" aria-hidden="true"></div>
  <div class="wrap hero-in">
        <div class="hero-art" aria-hidden="true">
      <div class="art-layer l1" data-depth="0.12"><span class="art-sun"></span></div>
      <div class="art-layer l2" data-depth="0.28"><svg viewBox="0 0 320 320"><path d="M10 290 C90 280 120 210 160 170 S240 90 310 30" fill="none" stroke="#141414" stroke-width="6" stroke-linecap="round"/><path d="M10 310 H310" stroke="#141414" stroke-width="2" stroke-dasharray="4 8"/></svg></div>
      <div class="art-layer l3" data-depth="0.45"><span class="art-tag">שוק</span><span class="art-tag t2">מתחרים</span><span class="art-tag t3">ביקוש</span></div>
    </div>
    <div class="hero-copy">
      <p class="eyebrow">מחקר שוק · צמיחה · ביצוע</p>
      <h1>לפני שמביאים לקוחות, <em>מבינים את השוק</em>.</h1>
      <p class="lead">אני יועץ לחברות B2B. מתחילים ממחקר: איפה הביקוש, מי המתחרים ואיפה יש הזדמנות. מכאן אפשר לעבור לביצוע, אתר, קמפיינים, תוכן ומדידה, או לקחת רק את המחקר.</p>
      <div class="hero-cta">
        <a class="btn" href="{wa_link('היי מורן, אשמח לשיחה קצרה על מחקר שוק וצמיחה')}" rel="nofollow">לקבוע שיחה קצרה</a>
        <a class="btn btn-ghost" href="#focus">במה אני עוסק</a>
      </div>
    </div>
  </div>
  <div class="wrap">
    <ul class="proof">
      <li><strong>10+</strong> שנים ב-Marketing, Product ו-Data</li>
      <li><strong>B2B</strong> חברות בשלבים של כניסה לשוק, מיצוב וצמיחה</li>
    </ul>
  </div>
</section>
{PARALLAX_JS}
<section class="wrap block" id="focus">
  <div class="sec-head rv"><p class="eyebrow">תחומים</p><h2>מההבנה ועד הביצוע</h2></div>
  <p class="lead rv">המחקר הוא נקודת ההתחלה, וגם מה שאפשר לקנות בנפרד. הביצוע הוא הכלים שבהם אני משתמש כדי לממש החלטות.</p>
  <div class="grid">{worlds}</div>
</section>
<section class="wrap block">
  <div class="sec-head rv"><p class="eyebrow">תהליך</p><h2>איך עובדים יחד</h2></div>
  <ol class="step-list">
    <li class="rv"><strong>מחקר</strong><span>תמונה של השוק, המתחרים והביקוש, כולל שיחות עם אנשים בתחום. מסתיים במסמך ברור: איפה אתם, איפה ההזדמנות ולאן כדאי ללכת.</span></li>
    <li class="rv"><strong>ביצוע</strong><span>אם רוצים, אני בונה ומריץ את התוכנית בעצמי: אתר, קמפיינים, תוכן ומדידה. מי שחקר את השוק הוא גם מי שמבצע.</span></li>
    <li class="rv"><strong>מדידה ושיפור</strong><span>כל ליד מחובר ל-CRM, כדי לראות מה מביא עסקאות ולא רק טפסים, ולשנות כיוון לפי מה שרואים.</span></li>
  </ol>
</section>
<section class="wrap block">
  <div class="sec-head rv"><p class="eyebrow">ניסיון</p><h2>עבדתי עם חברות כמו</h2></div>
  <div class="clients rv">{clients}</div>
</section>
{case_html}
<div class="wrap">{cta_box("רוצים לדבר על השוק שלכם?")}</div>
"""


def en(wa_link, case_html=""):
    worlds = _worlds([
        ("01", "Market and competitive research", "Where the demand is, who is already there, and which gap is still open. Includes interviews with potential customers and people in the field. Stands on its own.", "#focus"),
        ("02", "Market entry and go-to-market", "Where to enter, which customer to go after, how to position the offer and which channels to test first. For a startup with a product, or a company entering a new market.", "/en/services/market-research/"),
        ("03", "Digital execution, same person", "The one who researched the market also builds and runs it: SEO, Google Ads, websites and landing pages, content and automation. Direction and delivery stay together.", "/en/services/"),
        ("04", "Measurement", "Analytics, GA4 and CRO. Every action is tied to meetings and deals, and the direction changes based on what the numbers show.", "#focus"),
    ])
    clients = "".join(f"<span>{html.escape(c)}</span>" for c in CLIENTS)
    return f"""
<section class="hero hero-split">
  <div class="hero-glow" aria-hidden="true"></div>
  <div class="wrap hero-in">
        <div class="hero-art" aria-hidden="true">
      <div class="art-layer l1" data-depth="0.12"><span class="art-sun"></span></div>
      <div class="art-layer l2" data-depth="0.28"><svg viewBox="0 0 320 320"><path d="M10 290 C90 280 120 210 160 170 S240 90 310 30" fill="none" stroke="#141414" stroke-width="6" stroke-linecap="round"/><path d="M10 310 H310" stroke="#141414" stroke-width="2" stroke-dasharray="4 8"/></svg></div>
      <div class="art-layer l3" data-depth="0.45"><span class="art-tag">Market</span><span class="art-tag t2">Competitors</span><span class="art-tag t3">Demand</span></div>
    </div>
    <div class="hero-copy">
      <p class="eyebrow">Market research · Growth · Execution</p>
      <h1>Before you chase customers, <em>understand the market</em>.</h1>
      <p class="lead">I'm a consultant for B2B companies. We start with research: where the demand is, who the competitors are, and where the opening is. From there you can move into execution, meaning websites, campaigns, content and measurement, or take the research on its own.</p>
      <div class="hero-cta">
        <a class="btn" href="{wa_link('Hi Moran, I would like a short call about market research and growth')}" rel="nofollow">Book a short call</a>
        <a class="btn btn-ghost" href="#focus">What I work on</a>
      </div>
    </div>
  </div>
  <div class="wrap">
    <ul class="proof">
      <li><strong>10+</strong> years across marketing, product and data</li>
      <li><strong>B2B</strong> companies entering a market, positioning or growing</li>
    </ul>
  </div>
</section>
<section class="wrap block" id="focus">
  <div class="sec-head rv"><p class="eyebrow">Focus</p><h2>From understanding to execution</h2></div>
  <p class="lead rv">Research is the starting point, and it is something you can buy on its own. Execution is the set of tools I use to carry out the decisions.</p>
  <div class="grid">{worlds}</div>
</section>
<section class="wrap block">
  <div class="sec-head rv"><p class="eyebrow">Process</p><h2>How we work together</h2></div>
  <ol class="step-list">
    <li class="rv"><strong>Research</strong><span>A clear picture of the market, the competitors and the demand, including conversations with people in the field. It ends in a document you can act on: where you are, where the opening is, and where to go next.</span></li>
    <li class="rv"><strong>Execution</strong><span>If you want it, I build and run the plan myself: websites, campaigns, content and measurement. The person who researched the market is the one who executes.</span></li>
    <li class="rv"><strong>Measurement and iteration</strong><span>Every lead is connected to the CRM, so you can see what brings deals and not only form fills, and change direction based on what you see.</span></li>
  </ol>
</section>
<section class="wrap block">
  <div class="sec-head rv"><p class="eyebrow">Experience</p><h2>I have worked with companies like</h2></div>
  <div class="clients rv">{clients}</div>
</section>
{case_html}
<div class="wrap">{_cta(wa_link('Hi Moran, I would like a short call about market research and growth'), 'Want to talk about your market?', 'A short WhatsApp conversation, no commitment. I will tell you what I would look at first.', 'Send a WhatsApp message')}</div>
"""

PARALLAX_JS = ("<script>(function(){var L=document.querySelectorAll('.art-layer[data-depth]');"
    "if(!L.length||matchMedia('(prefers-reduced-motion: reduce)').matches)return;"
    "function u(){var y=scrollY;L.forEach(function(el){el.style.setProperty('--py',(-y*parseFloat(el.dataset.depth))+'px')})}"
    "addEventListener('scroll',u,{passive:true});u()})();</script>")
