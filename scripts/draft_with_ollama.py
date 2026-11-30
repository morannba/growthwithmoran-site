#!/usr/bin/env python3
"""Draft long-tail guides with the local Ollama model (runs on the Mac).

Reads content/topics.csv, and for each topic that has no draft and no published
guide yet, asks Ollama for a Hebrew draft and saves it to content/drafts/<slug>.md
with `status: draft`. Drafts are NOT published: build.py only reads content/guides/.
A draft is reviewed and rewritten (by Claude), then moved to content/guides/.

  python3 scripts/draft_with_ollama.py            # up to 3 new drafts
  python3 scripts/draft_with_ollama.py --limit 10
"""
import argparse
import csv
import json
import urllib.request
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOPICS = ROOT / "content" / "topics.csv"
DRAFTS = ROOT / "content" / "drafts"
GUIDES = ROOT / "content" / "guides"
MODEL = "gemma3:12b"
OLLAMA = "http://localhost:11434/api/generate"

PROMPT = """אתה כותב מדריך מקצועי בעברית לאתר של יועץ שיווק דיגיטלי ישראלי (Google Ads, GA4, Attribution, SEO, CRO).
קהל היעד: בעלי עסקים ומנהלי שיווק בישראל שמשקיעים בפרסום.

נושא: {title}
נקודות שחייבות להופיע: {notes}

כללים:
- 500 עד 800 מילים, בגוף ראשון של היועץ, פנייה ברבים ("אתם").
- פתיחה של 2-3 משפטים שעונה ישר על השאלה. בלי "בעולם הדיגיטלי של היום".
- 4 עד 6 כותרות משנה בפורמט Markdown "## ". רשימות עם "- " או "1. ".
- שמות כפתורים ותפריטים באנגלית כפי שהם בממשק, מודגשים עם **.
- אסור להמציא נתונים, אחוזים, מחקרים או ציטוטים. אם לא בטוח, לא לכתוב.
- בלי סיכום כללי בסוף ובלי קריאה לפעולה. רק התוכן.
- להחזיר רק את גוף המדריך ב-Markdown, בלי כותרת ראשית.
"""


def generate(prompt):
    req = urllib.request.Request(
        OLLAMA,
        data=json.dumps({"model": MODEL, "prompt": prompt, "stream": False, "options": {"temperature": 0.4}}).encode(),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=900) as r:
        return json.loads(r.read())["response"].strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=3)
    args = ap.parse_args()
    DRAFTS.mkdir(parents=True, exist_ok=True)
    done = 0
    with open(TOPICS, encoding="utf-8") as f:
        for t in csv.DictReader(f):
            slug = t["slug"].strip()
            if (DRAFTS / f"{slug}.md").exists() or (GUIDES / f"{slug}.md").exists():
                continue
            print(f"drafting: {slug}")
            body = generate(PROMPT.format(title=t["title"], notes=t.get("notes", "")))
            fm = (f"---\ntitle: {t['title']}\nkicker: {t['kicker']}\nservice: {t['service']}\n"
                  f"date: {date.today().isoformat()}\nstatus: draft\ndescription: \n---\n")
            (DRAFTS / f"{slug}.md").write_text(fm + body + "\n", encoding="utf-8")
            done += 1
            if done >= args.limit:
                break
    print(f"{done} new drafts in content/drafts/")


if __name__ == "__main__":
    main()
