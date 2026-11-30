# growthwithmoran.com

אתר סטטי (GitHub Pages מתיקיית `docs/`).

- תוכן: `content/services/`, `content/guides/`, `content/pages/` (Markdown עם front matter)
- בנייה: `python3 scripts/build.py` (בלי תלויות)
- מדריך חדש: קובץ `.md` חדש ב-`content/guides/` עם `title`, `description`, `service`, `date`, `kicker`, ואופציונלי `related` (slugs מופרדים בפסיק). מפת אתר, קישורים פנימיים ו-llms.txt נבנים אוטומטית.
- מייל ציבורי (אופציונלי): שורה אחת בקובץ `contact_email.txt`.
