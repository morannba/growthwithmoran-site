"""Preview-only homepage v3: new type system (Frank Ruhl Libre + Heebo), parallax hero, study layout."""
import html

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Frank+Ruhl+Libre:wght@300;500;700;900&family=Heebo:wght@300;400;500;700&display=swap" rel="stylesheet">')

CSS = """<style>
:root{--ink:#141414;--gold:#ffd23f;--paper:#fbfaf5;--mute:#5c5a53;--line:#141414;--serif:'Frank Ruhl Libre',serif;--sans:'Heebo',sans-serif}
body{background:var(--paper);font-family:var(--sans)}
.v3{max-width:1180px;margin:0 auto;padding:0 28px}
.v3 .top{display:flex;justify-content:space-between;align-items:center;padding:26px 0;border-bottom:1px solid var(--line)}
.v3 .top .mark{font-family:var(--serif);font-weight:900;font-size:22px}
.v3 .top nav a{margin-inline-start:22px;color:var(--ink);text-decoration:none;font-size:15px}
.v3 .hero{position:relative;min-height:86vh;display:grid;grid-template-columns:1.25fr .75fr;gap:40px;align-items:end;padding:80px 0 56px;overflow:hidden}
.v3 .hero h1{font-family:var(--serif);font-weight:900;font-size:clamp(46px,7.4vw,108px);line-height:1.02;margin:0;letter-spacing:-.01em}
.v3 .hero h1 em{font-style:normal;background:var(--gold);padding:0 .12em;box-decoration-break:clone;-webkit-box-decoration-break:clone}
.v3 .hero .sub{font-size:21px;line-height:1.7;color:var(--mute);max-width:44ch;margin-top:28px}
.v3 .plate{position:relative;height:420px}
.v3 .plate .layer{position:absolute;inset:0;transform:translate3d(0,var(--py,0),0);will-change:transform}
.v3 .plate .disc{position:absolute;width:300px;height:300px;border-radius:50%;background:var(--gold);right:0;top:0}
.v3 .plate .ring{position:absolute;width:420px;height:420px;border-radius:50%;border:1px solid var(--ink);left:-60px;top:-30px}
.v3 .plate .bar{position:absolute;left:20px;right:20px;bottom:0;height:2px;background:var(--ink)}
.v3 .plate .tag{position:absolute;background:var(--ink);color:var(--paper);font-size:14px;padding:8px 14px;border-radius:999px}
.v3 .sec{padding:72px 0;border-top:1px solid var(--line)}
.v3 .kick{font-size:13px;letter-spacing:.14em;text-transform:uppercase;color:var(--mute)}
.v3 .row{display:grid;grid-template-columns:200px 1fr;gap:36px;padding:34px 0;border-top:1px solid var(--line)}
.v3 .row:first-of-type{border-top:0}
.v3 .row h3{font-family:var(--serif);font-weight:700;font-size:34px;margin:0 0 10px;line-height:1.15}
.v3 .row p{margin:0;font-size:19px;line-height:1.7;max-width:60ch}
.v3 .num{font-family:var(--serif);font-size:64px;font-weight:300;color:var(--ink);line-height:1}
.v3 .ph{display:inline-block;margin-top:12px;font-size:13px;color:var(--mute);border:1px dashed var(--mute);padding:6px 10px}
.v3 .two{display:grid;grid-template-columns:1fr 1fr;gap:24px}
.v3 .two div{border:1px solid var(--line);padding:26px;background:#fff}
.v3 .two b{font-family:var(--serif);font-size:24px;display:block;margin-bottom:6px}
.v3 .end{padding:64px 0 90px;border-top:1px solid var(--line)}
.v3 .end p{font-family:var(--serif);font-size:clamp(30px,4vw,48px);line-height:1.2;margin:0 0 22px;max-width:22ch}
.v3 .end a{display:inline-block;background:var(--ink);color:var(--gold);padding:16px 26px;text-decoration:none;font-size:17px;border-radius:999px}
@media (max-width:820px){.v3 .hero{grid-template-columns:1fr;min-height:auto}.v3 .plate{height:300px}.v3 .row{grid-template-columns:1fr;gap:10px}.v3 .two{grid-template-columns:1fr}}
</style>"""

JS = ("<script>(function(){var L=[].slice.call(document.querySelectorAll('[data-d]'));if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;"
      "function u(){var y=scrollY;L.forEach(function(e){e.style.setProperty('--py',(-y*parseFloat(e.dataset.d))+'px')})}addEventListener('scroll',u,{passive:true});u()})();</script>")

def hero_he(sub, h1a, h1b, tags):
    return f"""<div class="v3">
<section class="hero">
  <div><span class="kick">מחקר · אסטרטגיה · ביצוע</span>
    <h1>{h1a} <em>{h1b}</em></h1>
    <p class="sub">{sub}</p></div>
  <div class="plate" aria-hidden="true">
    <div class="layer" data-d="0.10"><span class="ring"></span></div>
    <div class="layer" data-d="0.25"><span class="disc"></span></div>
    <div class="layer" data-d="0.45"><span class="tag" style="top:58%;left:10%">{tags[0]}</span><span class="tag" style="top:30%;right:8%">{tags[1]}</span></div>
    <span class="bar" style="bottom:0"></span>
  </div>
</section>"""

def hero_en(sub, h1a, h1b, tags):
    return hero_he(sub, h1a, h1b, tags)  # same markup; lang handled by page()

def body_he():
    return hero_he("אני מתחיל משאלה אחת: למי מוכרים, ומה הם משלמים היום כדי לפתור את הבעיה. התשובה קובעת לאן נכנסים, ורק אחר כך מה בונים.",
                   "לפני שמביאים לקוחות,", "מבינים את השוק.", ["שוק", "מתחרים"]) + """
<section class="sec">
  <div class="row"><div class="num">01</div><div><h3>למי מוכרים, ומה הבעיה שלהם?</h3><p>מחקר שוק והצעה ברורה לשאלה הזאת לפני שמוציאים תקציב. מתחילים מהלקוח, לא מהכלי.</p></div></div>
  <div class="row"><div class="num">02</div><div><h3>מה השוק אומר, בשיחות ובנתונים</h3><p>ביקוש, מתחרים, הפער שנשאר פתוח. כולל שיחות עם לקוחות פוטנציאליים ועם אנשים בתחום.</p><span class="ph">[placeholder: מספרי מחקר אמיתיים, באישור הלקוח]</span></div></div>
  <div class="row"><div class="num">03</div><div><h3>לאיזה שוק נכנסים, ובאיזה מסר</h3><p>שוק או שניים, עם הצעת ערך אחת לכל אחד. לא מפרסמים לפני שההחלטה ברורה.</p></div></div>
  <div class="row"><div class="num">04</div><div><h3>אותו אדם בונה ומריץ</h3><p>אתר ודפי נחיתה, SEO, Google Ads ומדידה עד הפגישה או העסקה. מי שכתב את ההחלטה הוא מי שמריץ אותה.</p><span class="ph">[placeholder: תוצאה אחת מביצוע אמיתי, עם מספר]</span></div></div>
</section>
<section class="sec">
  <div class="kick">מקרים</div>
  <div class="two" style="margin-top:22px"><div><b>fccid.info</b><p>אתר נתונים של לקוח, שאני מלווה ב-SEO. יותר מ-350 אלף רשומות.</p></div><div><b>[placeholder: חברה שנכנסה לשוק חדש]</b><p>מה נחקר, מה הוחלט, ומה נבנה.</p></div></div>
</section>
<section class="end"><p>שאלה אחת לשיחה קצרה: למי אתם מוכרים היום?</p><a href="#">וואטסאפ</a></section>
</div>"""
