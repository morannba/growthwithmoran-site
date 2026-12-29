"""Preview-only homepage direction: a research-study layout (not hero + cards).

Real facts only. Items marked [placeholder] wait for facts or photos from moran.
Not wired into build(); rendered by a preview script only.
"""
import html

STYLE = """<style>
.st{max-width:1120px;margin:0 auto;padding:48px 24px 80px}
.st .kick{font-family:'IBM Plex Mono',monospace;font-size:13px;letter-spacing:.08em;background:#ffd23f;display:inline-block;padding:4px 10px;border:2px solid #141414}
.st h1{font-family:'Secular One',sans-serif;font-size:clamp(38px,6vw,78px);line-height:1.05;margin:22px 0 18px;max-width:14ch}
.st .q{font-size:20px;max-width:58ch;color:#3a3a3a;line-height:1.6}
.st .row{display:grid;grid-template-columns:200px 1fr;gap:32px;border-top:2px solid #141414;padding:26px 0}
.st .row .n{font-family:'IBM Plex Mono',monospace;font-size:14px;color:#141414}
.st .row h2{font-family:'Secular One',sans-serif;font-size:28px;margin:0 0 8px}
.st .row p{margin:0;font-size:18px;line-height:1.6;max-width:62ch}
.st .ph{display:inline-block;margin-top:10px;font-family:'IBM Plex Mono',monospace;font-size:13px;background:#fff;border:1px dashed #141414;padding:6px 10px}
.st .cases{display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:18px}
.st .cases div{border:2px solid #141414;padding:20px;background:#fff}
.st .cases b{font-family:'Secular One',sans-serif;font-size:20px}
.st .end{margin-top:48px;border-top:2px solid #141414;padding-top:24px;font-size:22px}
@media (max-width:760px){.st .row{grid-template-columns:1fr;gap:10px}.st .cases{grid-template-columns:1fr}}
</style>"""

def he(wa):
    return f"""<div class="st">
<span class="kick">מחקר · אסטרטגיה · ביצוע</span>
<h1>מי שחוקר את השוק, הוא גם זה שבונה את הדרך אליו.</h1>
<p class="q">אני מתחיל משאלה אחת: למי מוכרים, ומה הם משלמים היום כדי לפתור את הבעיה. התשובה קובעת לאן נכנסים, ורק אחר כך מה בונים ואיך מודדים.</p>

<div class="row"><div class="n">01 / השאלה</div><div><h2>למי מוכרים, ומה הבעיה שלהם?</h2><p>מחקר שוק והצעה ברורה לשאלה הזאת לפני שמוציאים תקציב. מתחילים מהלקוח, לא מהכלי.</p></div></div>
<div class="row"><div class="n">02 / הממצאים</div><div><h2>מה השוק אומר, בשיחות ובנתונים</h2><p>ביקוש, מתחרים, הפער שנשאר פתוח. כולל שיחות עם לקוחות פוטנציאליים ועם אנשים בתחום. מה שלא נאמר בדוח, נשמע בשיחה.</p><span class="ph">[placeholder: מספרי מחקר אמיתיים ממחקר שביצעתי, בהסכמת הלקוח]</span></div></div>
<div class="row"><div class="n">03 / ההחלטה</div><div><h2>לאיזה שוק נכנסים, ובאיזה מסר</h2><p>שוק או שניים, עם הצעת ערך אחת לכל אחד. לא מתחילים לפרסם לפני שההחלטה ברורה.</p></div></div>
<div class="row"><div class="n">04 / הביצוע</div><div><h2>אותו אדם בונה ומריץ</h2><p>אתר ודפי נחיתה, SEO, Google Ads, מדידה עד הפגישה או העסקה ב-CRM. מי שכתב את ההחלטה הוא מי שמריץ אותה, וזה מה שמונע פער בין התוכנית לביצוע.</p><span class="ph">[placeholder: תוצאה אחת מביצוע אמיתי, עם מספר]</span></div></div>

<div class="row"><div class="n">מקרים</div><div>
<h2>מה כבר עשיתי בפועל</h2>
<div class="cases">
<div><b>fccid.info</b><p>אתר נתונים של לקוח, שאני מלווה ב-SEO. מאגר של יותר מ-350 אלף רשומות.</p></div>
<div><b>[placeholder: חברה שנכנסה לשוק חדש]</b><p>מה נחקר, מה הוחלט, ומה נבנה. נדרש אישור מהלקוח לפני פרסום.</p></div>
</div></div></div>

<div class="row"><div class="n">מי זה מתאים לו</div><div>
<div class="cases">
<div><b>סטארט-אפ עם מוצר</b><p>אין עדיין תשובה ברורה למי למכור, או באיזה שוק.</p></div>
<div><b>חברה שנכנסת לשוק חדש</b><p>רוצה להבין לפני שמשקיעה, לא אחרי.</p></div>
</div>
<p style="margin-top:14px">גם מחקר שתומך בעסקת מיזוג או רכישה (M&amp;A). זה מחקר שוק, לא ייעוץ פיננסי או שערוך.</p>
</div></div>

<div class="end">שאלה אחת לשיחה קצרה: למי אתם מוכרים היום? <a href="{wa}" rel="nofollow">וואטסאפ</a></div>
</div>"""

def en(wa):
    return f"""<div class="st">
<span class="kick">Research · Strategy · Execution</span>
<h1>Whoever researches the market also builds the way into it.</h1>
<p class="q">I start from one question: who you sell to, and what they pay today to solve the problem. The answer decides where to enter. Only then do we decide what to build and how to measure it.</p>

<div class="row"><div class="n">01 / The question</div><div><h2>Who do you sell to, and what problem do they have?</h2><p>Market research and a clear answer to that before any budget is spent. We start from the customer, not from the tool.</p></div></div>
<div class="row"><div class="n">02 / The findings</div><div><h2>What the market says, in conversations and data</h2><p>Demand, competitors, and the gap that is still open. Includes conversations with potential customers and with people in the field.</p><span class="ph">[placeholder: real research numbers from a past study, with client permission]</span></div></div>
<div class="row"><div class="n">03 / The decision</div><div><h2>Which market to enter, and with what message</h2><p>One or two markets, one value proposition for each. We do not start buying traffic before the decision is clear.</p></div></div>
<div class="row"><div class="n">04 / The execution</div><div><h2>The same person builds and runs it</h2><p>Websites and landing pages, SEO, Google Ads, measurement through to meetings and deals in the CRM. The person who wrote the decision is the one who runs it, so the plan and the work do not drift apart.</p><span class="ph">[placeholder: one result from real execution, with a number]</span></div></div>

<div class="row"><div class="n">Cases</div><div>
<h2>What I have done in practice</h2>
<div class="cases">
<div><b>fccid.info</b><p>A data site owned by a client, where I work on SEO. More than 350 thousand records.</p></div>
<div><b>[placeholder: a company that entered a new market]</b><p>What was researched, what was decided, and what was built. Needs client approval before publishing.</p></div>
</div></div></div>

<div class="row"><div class="n">Who it fits</div><div>
<div class="cases">
<div><b>A startup with a product</b><p>No clear answer yet on who to sell to, or in which market.</p></div>
<div><b>A company entering a new market</b><p>Wants to understand the market before investing, not after.</p></div>
</div>
<p style="margin-top:14px">Also research that supports an acquisition or merger (M&amp;A). This is market research, not financial advice or valuation.</p>
</div></div>

<div class="end">One question for a short call: who do you sell to today? <a href="{wa}" rel="nofollow">WhatsApp</a></div>
</div>"""
