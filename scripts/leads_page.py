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
# H1 matches the ad group the click came from (?g=...); default covers the main keyword.
H1 = "ניהול קמפיינים בגוגל שמביא לידים, לא רק קליקים"
H1_BY_GROUP = {
    "ppc": "קידום ממומן בגוגל שמביא לידים, לא רק קליקים",
    "expert": "מומחה גוגל אדס שמביא לכם לידים, לא רק קליקים",
}
TITLE = "ניהול קמפיינים בגוגל: קידום ממומן שמביא לידים"
DESCRIPTION = "ניהול קמפיינים בגוגל וקידום ממומן: קמפיין, דף נחיתה ומדידה עד המכירה, בניהול חודשי. לעסקים שמשקיעים ₪3,000 ומעלה בחודש בפרסום."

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


H1_JS = "<script>(function(){var m=" + json.dumps(H1_BY_GROUP, ensure_ascii=False) + ",g=new URLSearchParams(location.search).get('g');if(g&&m[g])document.getElementById('lp-h1').textContent=m[g]})()</script>"

def body(wa_link):
    wa = html.escape(wa_link("היי מורן, הגעתי מגוגל ואשמח לשמוע על קמפיין לידים"))
    return f"""
<section class="wrap lp-hero">
  <div>
    <p class="eyebrow">ניהול קמפיינים ממומנים · מומחה גוגל אדס</p>
    <h1 id="lp-h1">{H1}</h1>
    {H1_JS}
    <p class="lead">ניהול קמפיינים ממומנים בגוגל אדס: קמפיין חיפוש, דף נחיתה ומדידה עד המכירה, בניהול חודשי של מומחה גוגל אדס עצמאי. לא דוח קליקים, אלא לידים שאפשר לעבוד איתם.</p>
    <ul class="lp-points">
      <li>קמפיין קידום ממומן בגוגל על הביטויים שהלקוחות שלכם באמת מחפשים</li>
      <li>דף נחיתה שבנוי להמיר, עם טופס שמסנן פניות לא רלוונטיות</li>
      <li>מעקב מכל קליק ועד ליד ומכירה, ודוח שקוף כל שבוע</li>
      <li>מנהל הקמפיינים הוא גם מי שמדבר איתכם, בלי חברת PPC באמצע</li>
    </ul>
  </div>
  {FORM}
</section>

<section class="wrap block">
  <h2>הבעיה</h2>
  <p class="lead">רוב העסקים משלמים לגוגל על קליקים, ולא יודעים איזה מהם הפך ללקוח. החשבון מדווח על "המרות", המכירות לא זזות, ואף אחד לא יודע להגיד איפה הכסף הולך לאיבוד.</p>
</section>

<section class="wrap block">
  <h2>איך עובד קידום ממומן בגוגל</h2>
  <div class="lp-steps">
    <div><b>1</b><h3>בונים</h3><p>מחקר ביטויים, קמפיין חיפוש ודף נחיתה שמותאם לשירות שלכם.</p></div>
    <div><b>2</b><h3>מודדים</h3><p>מעקב המרות נכון בגוגל אדס וב-GA4, וחיבור של כל ליד למקור שלו.</p></div>
    <div><b>3</b><h3>משפרים</h3><p>כל שבוע: מנקים חיפושים לא רלוונטיים, מזיזים תקציב למה שמביא לקוחות ובודקים מסרים.</p></div>
  </div>
</section>

<section class="wrap block">
  <h2>מה כולל ניהול הקמפיינים בגוגל כל חודש</h2>
  <ul class="lp-points">
    <li>ניהול שוטף של קמפיינים בגוגל אדס</li>
    <li>דף נחיתה ועדכונים שלו לפי מה שהנתונים מראים</li>
    <li>מעקב לידים מהקליק ועד המכירה</li>
    <li>דוח קצר כל שבוע ושיחת סיכום חודשית</li>
  </ul>
</section>

<section class="wrap block">
  <h2>עבדתי עם</h2>
  <div class="lp-clients"><span>Level Access</span><span>UserWay</span><span>Revuze</span><span>William Hill</span><span>XL Media</span></div>
</section>

<section class="wrap block">
  <h2>למי זה מתאים</h2>
  <div class="lp-fit">
    <div class="yes"><h3>מתאים</h3><p>עסקים שמשקיעים ₪3,000 ומעלה בחודש בפרסום, או מוכנים להתחיל ברמה הזו, ורוצים לדעת בדיוק מה כל שקל מביא.</p></div>
    <div><h3>פחות מתאים</h3><p>מי שמחפש קמפיין חד פעמי של כמה מאות שקלים, או ניסיון חינם בלי מדידה.</p></div>
  </div>
</section>

<section class="wrap block lp-faq">
  <h2>שאלות נפוצות</h2>
  <details><summary>כמה עולה ניהול קמפיינים בגוגל?</summary><p>ניהול קמפיינים בגוגל עולה דמי ניהול חודשיים קבועים, בנפרד מתקציב המדיה שמשולם ישירות לגוגל. המחיר תלוי בהיקף, ונסגור אותו בשיחת ההתאמה.</p></details>
  <details><summary>תוך כמה זמן מגיעים לידים?</summary><p>בדרך כלל הקמפיין עולה תוך שבוע. לידים ראשונים מגיעים כבר בימים הראשונים, ואת התמונה האמיתית של עלות לליד רואים אחרי 3 עד 4 שבועות.</p></details>
  <details><summary>יש לי כבר חשבון גוגל אדס, אפשר להמשיך ממנו?</summary><p>כן. מתחילים מבדיקה של החשבון הקיים, ולרוב יש בו כסף שאפשר להפסיק לבזבז כבר בשבוע הראשון.</p></details>
  <details><summary>מה ההבדל בין מומחה גוגל אדס עצמאי לחברת PPC?</summary><p>בחברת PPC החשבון עובר בדרך כלל לאיש צוות זוטר. כאן מי שבונה את הקמפיין הוא גם מי שמנהל אותו ומדבר איתכם, עם ניסיון בחברות כמו Level Access ו-UserWay.</p></details>
  <details><summary>צריך אתר?</summary><p>לא חובה. אם אין דף מתאים, דף הנחיתה הוא חלק מהשירות.</p></details>
</section>

<section class="wrap block" style="text-align:center">
  <a class="btn" href="#form">לתאם שיחת התאמה</a>
  <p style="margin-top:14px">או ב<a href="{wa}" rel="nofollow">וואטסאפ</a></p>
</section>
{LEAD_JS}
"""
