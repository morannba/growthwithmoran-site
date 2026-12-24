"""Paid-traffic landing page: growthwithmoran.com/leads/ (Google Ads, noindex).

Form posts to Web3Forms (delivers to moran's Gmail) and fires the Google Ads
"Submit lead form" conversion (with enhanced-conversion user data) on success.
The Google tag and the WhatsApp click event are loaded on every page by build.py.
"""
import html
import json

WEB3FORMS_KEY = "4787cd2e-e46f-48c2-aabe-cf38d67b1ad3"  # public by design (Web3Forms)
ADS_ID = "AW-979361646"
ADS_LEAD_SEND_TO = "AW-979361646/dqECCN6cjfEaEO6-_9ID"

PATH = "/leads/"
# Hero text matches the ad group the click came from (?g=...).
# Default = "יועץ שיווק" ad group; "expert" = "מומחה גוגל אדס" ad group.
HERO = {
    "eyebrow": "לחברות B2B · יועץ שיווק דיגיטלי",
    "h1": "יועץ שיווק לחברות B2B: לידים איכותיים, לא רק קליקים",
    "lead": "יועץ שיווק דיגיטלי שגם עושה את העבודה: בונה את תוכנית השיווק, מריץ את הקמפיינים בגוגל ומחבר את המדידה ל-CRM, כדי שתדעו איזה ערוץ מביא עסקאות.",
}
HERO_BY_GROUP = {
    "expert": {
        "eyebrow": "לחברות B2B · מומחה גוגל אדס",
        "h1": "מומחה גוגל אדס לחברות B2B: לידים איכותיים, לא רק קליקים",
        "lead": "מומחה גוגל אדס עצמאי לחברות B2B: קמפיין חיפוש, דף נחיתה ומדידה עד העסקה ב-CRM, בניהול חודשי. מי שבונה את הקמפיין הוא גם מי שמנהל אותו ומדבר איתכם.",
    },
}
TITLE = "יועץ שיווק לחברות B2B: לידים מגוגל, לא רק קליקים"
DESCRIPTION = "יועץ שיווק דיגיטלי ומומחה גוגל אדס לחברות B2B: תוכנית שיווק, קמפיינים בגוגל ומדידה עד העסקה ב-CRM. לחברות שמשקיעות ₪3,000 ומעלה בחודש בפרסום."

EXTRA_HEAD = f"""<meta name="robots" content="noindex">
<style>
.lp-hero{{display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:start;padding-top:48px;padding-bottom:24px}}
.lp-hero h1{{font-size:clamp(34px,5vw,54px);margin:0 0 16px}}
.lp-hero .lead{{font-size:20px;color:var(--muted);margin:0 0 22px}}
.lp-points{{list-style:none;padding:0;margin:0 0 8px}}
.lp-points li{{padding:8px 30px 8px 0;position:relative;font-weight:600}}
.lp-points li::before{{content:"";position:absolute;right:0;top:15px;width:16px;height:16px;border-radius:50%;background:var(--gold);box-shadow:inset 0 0 0 4px var(--ink)}}
.lp-form{{background:var(--surface);border:2px solid var(--ink);border-radius:16px;padding:26px;box-shadow:6px 6px 0 var(--ink)}}
.lp-form h2{{margin:0 0 6px;font-size:26px}}
.lp-form p.sub{{margin:0 0 16px;color:var(--muted);font-size:15px}}
.lp-form label{{display:block;font-weight:600;font-size:14px;margin:10px 0 4px}}
.lp-form input,.lp-form select{{width:100%;font:inherit;font-size:16px;padding:11px 12px;border:1px solid var(--line);border-radius:10px;background:#fff}}
.lp-form input:focus,.lp-form select:focus{{outline:2px solid var(--gold);border-color:var(--ink)}}
.lp-form button{{width:100%;margin-top:18px;justify-content:center;cursor:pointer;font-size:18px}}
.lp-form{{position:relative}}.lp-form .hp{{position:absolute;width:1px;height:1px;opacity:0;overflow:hidden;clip:rect(0 0 0 0);pointer-events:none}}
.lp-form .msg{{margin:12px 0 0;font-weight:600}}
.lp-form .fine{{font-size:13px;color:var(--muted);margin:10px 0 0}}
.lp-steps{{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;margin:18px 0 0}}
.lp-steps div{{background:var(--surface);border:1px solid var(--line);border-radius:16px;padding:22px}}
.lp-steps b{{display:inline-block;background:var(--gold);border-radius:8px;padding:0 10px;margin-bottom:8px;font-family:var(--serif)}}
.lp-fit{{display:grid;grid-template-columns:1fr 1fr;gap:20px}}
.lp-fit div{{border-radius:16px;padding:22px;border:1px solid var(--line);background:var(--surface)}}
.lp-fit div.yes{{border:2px solid var(--ink)}}
.lp-clients{{display:flex;flex-wrap:wrap;gap:12px 28px;font-family:var(--serif);font-size:22px;opacity:.8;margin-top:10px}}
.lp-faq details{{border-bottom:1px solid var(--line);padding:14px 0}}
.lp-faq summary{{font-weight:700;cursor:pointer}}
@media (max-width:860px){{.lp-hero,.lp-fit,.lp-steps{{grid-template-columns:1fr}}.lp-hero{{gap:28px;padding-top:24px}}.lp-form{{padding:20px;box-shadow:4px 4px 0 var(--ink)}}}}
</style>"""

LEAD_JS = """<script>
window.gwmLead=function(f){var m=f.querySelector('.msg'),b=f.querySelector('button'),d={};
new FormData(f).forEach(function(v,k){d[k]=v});if(d.company_fax){return false}delete d.company_fax;
if(!d.budget){m.textContent='נא לבחור תקציב פרסום חודשי';return false}
var q=new URLSearchParams(location.search);['utm_source','utm_medium','utm_campaign','utm_term','gclid'].forEach(function(k){if(q.get(k))d[k]=q.get(k)});
d.page=location.href;b.disabled=true;m.textContent='שולח...';
d.access_key='""" + WEB3FORMS_KEY + """';d.subject='ליד מגוגל: '+(d.business||d.name||'')+' | תקציב '+d.budget;d.from_name='growthwithmoran.com/leads';d.replyto=d.email;d.botcheck='';
fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify(d)})
.then(function(r){return r.json()}).then(function(j){if(j.success){
var fit=(d.budget==='3,000-10,000'||d.budget==='10,000+');
f.innerHTML='<h2>תודה, קיבלתי!</h2><p>'+(fit?'אחזור אליכם עוד היום או מחר בבוקר לתיאום שיחת התאמה קצרה.':'קיבלתי את הפרטים ואחזור אליכם. בינתיים אפשר לקרוא את <a href="/guides/">המדריכים באתר</a>.')+'</p>';
try{gtag('set','user_data',{email:d.email,phone_number:(d.phone||'').replace(/^0/,'+972').replace(/[^+\\d]/g,'')});gtag('event','conversion',{send_to:'""" + ADS_LEAD_SEND_TO + """',value:fit?1000:50,currency:'ILS'});gtag('event','generate_lead',{lead_budget:d.budget})}catch(e){}
}else{m.textContent=j.message||'משהו השתבש, אפשר לנסות שוב או לשלוח וואטסאפ';b.disabled=false}})
.catch(function(){m.textContent='בעיית רשת, אפשר לנסות שוב';b.disabled=false});return false};
</script>"""

FORM = """<form class="lp-form" id="form" onsubmit="return gwmLead(this)">
  <h2>שיחת התאמה של 20 דקות</h2>
  <p class="sub">משאירים פרטים, ואחזור אליכם לשיחה קצרה: מה המצב היום ומה הייתי עושה.</p>
  <label for="f-name">שם</label><input id="f-name" name="name" required autocomplete="name">
  <label for="f-phone">טלפון</label><input id="f-phone" name="phone" type="tel" required autocomplete="tel" inputmode="tel">
  <label for="f-email">אימייל</label><input id="f-email" name="email" type="email" required autocomplete="email">
  <label for="f-site">אתר העסק</label><input id="f-site" name="website" placeholder="example.co.il" autocomplete="url">
  <label for="f-biz">תחום העסק</label><input id="f-biz" name="business" placeholder="למשל: משרד עורכי דין, קליניקה, חברת תוכנה">
  <label for="f-budget">תקציב פרסום חודשי (בלי דמי ניהול)</label>
  <select id="f-budget" name="budget" required>
    <option value="">לבחור</option>
    <option value="אין עדיין">עדיין אין תקציב פרסום</option>
    <option value="עד 3,000">עד ₪3,000</option>
    <option value="3,000-10,000">₪3,000 עד ₪10,000</option>
    <option value="10,000+">₪10,000 ומעלה</option>
  </select>
  <label for="f-goal">מה הכי חשוב עכשיו?</label>
  <select id="f-goal" name="goal">
    <option value="יותר לידים">יותר לידים</option>
    <option value="לידים זולים יותר">לידים זולים יותר</option>
    <option value="לדעת מה עובד">לדעת מה באמת עובד</option>
    <option value="להתחיל לפרסם">להתחיל לפרסם בגוגל</option>
  </select>
  <input name="company_fax" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <button class="btn" type="submit">לתאם שיחת התאמה</button>
  <p class="msg" role="status"></p>
  <p class="fine">הפרטים משמשים רק כדי לחזור אליכם.</p>
</form>"""


HERO_JS = ("<script>(function(){var m=" + json.dumps(HERO_BY_GROUP, ensure_ascii=False) + ",g=new URLSearchParams(location.search).get('g'),v=g&&m[g];"
           "if(v){['eyebrow','h1','lead'].forEach(function(k){document.getElementById('lp-'+k).textContent=v[k]})}})()</script>")

def body(wa_link):
    wa = html.escape(wa_link("היי מורן, הגעתי מגוגל ואשמח לשמוע על ייעוץ שיווקי"))
    return f"""
<section class="wrap lp-hero">
  <div>
    <p class="eyebrow" id="lp-eyebrow">{HERO["eyebrow"]}</p>
    <h1 id="lp-h1">{HERO["h1"]}</h1>
    <p class="lead" id="lp-lead">{HERO["lead"]}</p>
    {HERO_JS}
    <ul class="lp-points">
      <li>תוכנית שיווק דיגיטלי: באילו ערוצים להשקיע ובכמה</li>
      <li>קמפיינים בגוגל אדס שמכוונים למקבלי החלטות, לא לכל מי שמחפש</li>
      <li>מדידה מהקליק ועד העסקה ב-CRM (HubSpot, Salesforce)</li>
      <li>יועץ אחד שגם מבצע, בלי סוכנות באמצע</li>
    </ul>
  </div>
  {FORM}
</section>

<section class="wrap block">
  <h2>הבעיה</h2>
  <p class="lead">בחברות B2B מחזור המכירה ארוך, והקמפיינים מדווחים על טפסים ולא על עסקאות. גוגל לומד להביא עוד טפסים זולים, צוות המכירות מקבל פניות לא רלוונטיות, ואף אחד לא יודע איזה ערוץ באמת מביא לקוחות.</p>
</section>

<section class="wrap block">
  <h2>איך עובד ייעוץ שיווקי איתי</h2>
  <div class="lp-steps">
    <div><b>1</b><h3>אבחון ותוכנית</h3><p>בודקים מה קיים: אתר, קמפיינים, מדידה ו-CRM. מחליטים על ערוצים, מסרים ותקציב.</p></div>
    <div><b>2</b><h3>ביצוע</h3><p>קמפיינים בגוגל אדס, דפי נחיתה וטפסים שמסננים פניות לא רלוונטיות.</p></div>
    <div><b>3</b><h3>מדידה עד העסקה</h3><p>חיבור כל ליד ל-CRM, כדי שהקמפיינים ילמדו מעסקאות ולא מטפסים. שיפור כל שבוע.</p></div>
  </div>
</section>

<section class="wrap block">
  <h2>מה מקבלים כל חודש</h2>
  <ul class="lp-points">
    <li>ייעוץ שיווקי ופגישת תכנון חודשית</li>
    <li>ניהול שוטף של קמפיינים בגוגל אדס</li>
    <li>דפי נחיתה ועדכונים שלהם לפי מה שהנתונים מראים</li>
    <li>מעקב לידים מהקליק ועד העסקה, ודוח קצר כל שבוע</li>
  </ul>
</section>

<section class="wrap block">
  <h2>עבדתי עם</h2>
  <div class="lp-clients"><span>Level Access</span><span>UserWay</span><span>Revuze</span><span>William Hill</span><span>XL Media</span></div>
</section>

<section class="wrap block">
  <h2>למי זה מתאים</h2>
  <div class="lp-fit">
    <div class="yes"><h3>מתאים</h3><p>חברות B2B, כמו תוכנה, שירותים לעסקים ותעשייה, שמשקיעות ₪3,000 ומעלה בחודש בפרסום או מוכנות להתחיל ברמה הזו, ורוצות לדעת מה כל שקל מביא.</p></div>
    <div><h3>פחות מתאים</h3><p>עסקים שמוכרים לצרכן הפרטי, או מי שמחפש קמפיין חד פעמי של כמה מאות שקלים.</p></div>
  </div>
</section>

<section class="wrap block lp-faq">
  <h2>שאלות נפוצות</h2>
  <details><summary>כמה עולה יועץ שיווק?</summary><p>דמי ייעוץ וניהול חודשיים קבועים, בנפרד מתקציב המדיה שמשולם ישירות לגוגל. המחיר תלוי בהיקף, ונסגור אותו בשיחת ההתאמה.</p></details>
  <details><summary>מה ההבדל בין יועץ שיווק לסוכנות?</summary><p>בסוכנות החשבון עובר בדרך כלל לאיש צוות זוטר. כאן מי שבונה את התוכנית הוא גם מי שמריץ את הקמפיינים ומדבר איתכם.</p></details>
  <details><summary>יש לנו כבר חשבון גוגל אדס, אפשר להמשיך ממנו?</summary><p>כן. מתחילים מבדיקה של החשבון הקיים, ולרוב יש בו כסף שאפשר להפסיק לבזבז כבר בשבוע הראשון.</p></details>
  <details><summary>תוך כמה זמן רואים תוצאות?</summary><p>הקמפיין עולה בדרך כלל תוך שבוע. לידים ראשונים מגיעים בימים הראשונים, ואת עלות הליד והעסקה האמיתית רואים אחרי 4 עד 8 שבועות, לפי אורך מחזור המכירה.</p></details>
  <details><summary>צריך אתר?</summary><p>לא חובה. אם אין דף מתאים, דף הנחיתה הוא חלק מהשירות.</p></details>
</section>

<section class="wrap block" style="text-align:center">
  <a class="btn" href="#form">לתאם שיחת התאמה</a>
  <p style="margin-top:14px">או ב<a href="{wa}" rel="nofollow">וואטסאפ</a></p>
</section>
{LEAD_JS}
"""
