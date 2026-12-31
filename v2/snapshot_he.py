"""Hebrew version of the sample market snapshot (en/market-research/sample-ai-recruiting-us/).

Same data and chart as the English page; build.py passes them in. Search terms stay in English (they are US searches).
"""
import html as H

SEARCH = [("construction staffing", 720), ("how to hire construction workers", 390), ("construction labor shortage", 260),
          ("construction recruiting", 210), ("healthcare recruiting software", 40), ("restaurant hiring software", 40),
          ("manufacturing recruiting software", 20), ("home care recruiting", 10), ("trucking recruiting software", 10)]
ROWS = ["Construction", "Civil Engineering", "Personal Care & Home Health", "Therapy", "Physicians & Surgeons", "Nursing",
        "Production & Manufacturing", "Software Development"]


def snapshot_he_body(d, sec, svg, nm, hi):
    c, ce = sec["Construction"], sec["Civil Engineering"]
    tbl = "".join(f'<tr class="{"hi" if hi[r] == "c" else ""}"><td>{H.escape(nm(r))}</td><td class="n">{sec[r]["total"]:.0f}</td>'
                  f'<td class="n" dir="ltr">{sec[r]["yoy"]:+.1f}%</td><td class="n" dir="ltr">{sec[r]["stale"]:.2f}×</td></tr>' for r in ROWS)
    bars = "".join(f'<div class="bar{" c" if "construction" in k else ""}"><span dir="ltr">{H.escape(k)}</span><div class="tr"><i style="width:{v/720*100:.1f}%"></i></div>'
                   f'<span class="val">{v:,} בחודש</span></div>' for k, v in SEARCH)
    return f"""
<section class="snap-h dark"><div class="wrap">
<span class="tag">תמונת שוק · מחקר לדוגמה, ביוזמה שלי · נתונים נכון ל-{d['asof']}</span>
<h1>מוצר גיוס מבוסס AI שנכנס לארה"ב צריך להתחיל <em>בבנייה,</em> לא בבריאות.</h1>
<p class="lede">השאלה: לסטארט-אפ ישראלי יש מוצר גיוס מבוסס AI שמתאים לכל מעסיק. לאיזה ענף בארה"ב להיכנס קודם? תמונת השוק הזו עונה על כך מנתונים פתוחים, באותה דרך שעובד מחקר מלא, בקנה מידה קטן יותר.</p>
<div class="figs">
<div><b>{c['total']:.0f}</b><span>מודעות דרושים בבנייה ב-Indeed, מול 100 בפברואר 2020. בהנדסה אזרחית: {ce['total']:.0f}.</span></div>
<div><b class="c"><bdi>{c['stale']:.1f}×</bdi></b><span>משרות בנייה פתוחות לכל משרה חדשה, בהשוואה ל-2020. משרות נשארות פתוחות יותר זמן.</span></div>
<div><b><bdi>720 vs 40</bdi></b><span>חיפושים חודשיים בארה"ב של <bdi>"construction staffing"</bdi> מול <bdi>"healthcare recruiting software"</bdi>.</span></div>
</div></div></section>

<section class="sec pale"><div class="wrap">
<div class="head"><h2>איפה הכי <em>קשה</em> לגייס</h2><p>כל נקודה היא אחד מ-47 תחומי משרות ש-Indeed עוקבת אחריהם. ימינה: יותר מודעות מאשר לפני הקורונה. למעלה: משרות פתוחות מצטברות מהר יותר ממשרות חדשות, סימן שקשה לאייש אותן. הפינה הימנית העליונה היא המקום שבו למוצר גיוס יש הכי הרבה כאב לפתור.</p></div>
<div class="plot rv">{svg}<p class="cap">מקור: מדד מודעות הדרושים של Indeed Hiring Lab לפי תחום, ממוצעים של 4 שבועות עד {d['asof']}. ציר אנכי: מדד סך המודעות חלקי מדד המודעות החדשות (שניהם 100 בפברואר 2020).</p></div>
<table class="tbl rv"><thead><tr><th>תחום</th><th class="n">מודעות מול 2020</th><th class="n">שינוי בשנה</th><th class="n">פתוחות לכל חדשה</th></tr></thead><tbody>{tbl}</tbody></table>
</div></section>

<section class="sec dark"><div class="wrap">
<div class="head"><h2>בבריאות יש את הכאב, <em>וגם את הצפיפות.</em></h2><p>משרות הבריאות מראות את הביקוש הגבוה מכולם. בדיוק בגלל זה שחקני AI מתמחים עם מימון כבר נמצאים שם. בבנייה יש כמעט אותו כאב, עם שדה תחרות דליל ומוקדם יותר.</p></div>
<div class="vs">
<div><span class="v">בריאות</span><h3>צפוף וממומן היטב</h3><ul>
<li><b>שחקני AI ייעודיים עם מימון טרי:</b> Take2 AI (סוכני גיוס לבריאות), Carefam (פנייה וסינון הסמכות), Vali Health ו-Zingage (כוח אדם לטיפול ביתי).</li>
<li><b>הוותיקים יורדים לשוק:</b> iCIMS השיקה במרץ 2026 מוצר לגיוס בהיקפים גדולים.</li>
<li><b>הרכישה איטית:</b> מערכות בתי חולים, הסמכות ורגולציה מאריכות את המכירה.</li></ul></div>
<div class="pick"><span class="v">בנייה</span><h3>כאב אמיתי, שדה מוקדם</h3><ul>
<li><b>יש מתמחים, אבל הם צעירים:</b> Skillit (בגיבוי הקבלנים DPR ו-Suffolk), Propel People, TradeTalent, ו-VeroSkills שמוכרת לחברות השמה.</li>
<li><b>המתחרה האמיתי הוא חברת ההשמה.</b> קבלנים מאיישים משרות מקצועיות דרך חברות השמה, ומשלמים להן עמלה.</li>
<li><b>הקונים נגישים:</b> בעלים ומנהלי תפעול בחברות קבלנות בינוניות, שוק מרוכז שעובד על קשרים.</li></ul></div>
</div>
<p class="src">רשימת המתחרים מאתרי החברות, הודעות לעיתונות ומעקבי מימון פתוחים, דצמבר 2026. סכומי המימון לא אומתו ולכן לא מופיעים.</p>
</div></section>

<section class="sec pale"><div class="wrap">
<div class="head"><h2>קונים מחפשים <em>אנשים,</em> לא תוכנה.</h2><p>כמעט אף אחד בארה"ב לא מחפש "תוכנת גיוס" לפי ענף. קבלנים מחפשים השמה ואיך לגייס. מוצר שממצב את עצמו מול עמלות חברות ההשמה מדבר בשפה שלהם, והעונה חשובה: שאלות על גיוס מזנקות לפני הסתיו.</p></div>
<div class="bars rv">{bars}</div>
<p class="src">נפח חיפוש חודשי ב-Google Ads, ארה"ב, ממוצע דצמבר 2025 עד נובמבר 2026, דרך DataForSEO. <bdi>"how to hire construction workers"</bdi> עמד בממוצע על 390 אבל הגיע ל-2,400 בספטמבר 2026.</p>
</div></section>

<section class="sec"><div class="wrap">
<div class="head"><h2>ההמלצה: <em>איפה להיכנס</em></h2><p>ההמלצה, ומה היה גורם לי לשנות אותה.</p></div>
<div class="rec">
<div><h3>ההחלטה</h3><ol>
<li><b>פלח:</b> קבלני בנייה מסחרית בינוניים שמגייסים בעלי מקצוע, לא בתי חולים ולא עסקים קטנים כלליים.</li>
<li><b>מסר:</b> לאייש משרות מקצועיות מהר יותר מחברת השמה, בלי העמלה שלה.</li>
<li><b>בדיקות ראשונות:</b> קמפיינים בחיפוש על כוונות השמה וגיוס לפני עונות הגיוס של האביב והסתיו; פיילוט שותפות עם חברת השמה אחת; 15 עד 20 שיחות עם מנהלי תפעול אצל קבלנים.</li>
<li><b>ההוכחה שצריך לאסוף:</b> ימים עד איוש משרה מקצועית, ועלות לגיוס מול חברת ההשמה.</li></ol></div>
<div><h3>מה ישנה את זה</h3><ol>
<li>השיחות מראות שקבלנים קשורים לחברות השמה ולא יחליפו אותן.</li>
<li>תמיכת השפות של המוצר או זרימה מבוססת SMS לא מתאימות לעובדי שטח.</li>
<li>הביקוש בבנייה יורד ב-2027. כרגע המודעות עלו ב-<span dir="ltr">{c['yoy']:+.1f}%</span> בשנה, אז שווה לעקוב כל חודש.</li></ol></div>
</div></div></section>

<section class="sec pale"><div class="wrap">
<div class="head"><h2>הגבולות של תמונת השוק הזו</h2><p>מה מחקר מלא היה מוסיף.</p></div>
<div class="limits">
<p>המוצר היפותטי ואף חברה לא הזמינה את המחקר. הוא מראה את השיטה ואת סוג התשובה, לא ייעוץ לעסק מסוים.</p>
<p>היחס "פתוחות לכל חדשה" הוא אינדיקציה לכמה קשה לאייש משרות. הוא לא מודד ישירות זמן איוש, והוא יכול לעלות גם כשמעסיקים משאירים מודעות ישנות באוויר.</p>
<p>התחומים של Indeed הם סוגי משרות, לא ענפים: "בנייה" כולל משרות בנייה בכל מקום שבו פורסמו.</p>
<p>מחקר מלא היה מוסיף שיחות עם לקוחות, נתוני תמחור וזכייה והפסד מהחברה עצמה, ורשימה מתועדפת של חברות יעד.</p>
</div>
<p class="src">מקורות: <a href="https://github.com/hiring-lab/job_postings_tracker">Indeed Hiring Lab job postings tracker</a> · <a href="https://hiringlab.indeed.com/2026/12/22/us-labor-market-snapshot-december-2026/">Indeed Hiring Lab, US Labor Market Snapshot, December 2026</a> · נפח חיפוש מ-Google Ads דרך DataForSEO · <a href="https://www.enr.com/articles/63275-suffolk-ventures-dpr-construction-invest-in-ai-enabled-skilled-labor-platform-skillit">ENR על Skillit</a> · <a href="https://www.prnewswire.com/news-releases/propel-people-launches-ai-assistants-to-help-construction-and-skilled-trade-employers-hire-faster-302646015.html">הודעת Propel People</a> · <a href="https://newmarketpitch.com/blogs/news/ai-recruiting-list-deals">מעקב מימון של חברות גיוס AI</a></p>
</div></section>
{{close}}"""
