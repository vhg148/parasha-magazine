# תוכנית מימוש — מגזין "שיעורי הרב אליהו · פרשת השבוע"

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** אתר מגזין סטטי ב-GitHub Pages עם 24 גיליונות פרשת שבוע, קריאה מובייל-פירסט בקו "דיו על נייר".

**Architecture:** אתר סטטי טהור. `data/issues.json` = מקור אמת למטא-דאטה; `content/<slug>.html` = פרגמנט תוכן ערוך לכל גיליון; `scripts/build.py` מרנדר מהם את `index.html` ואת `issues/<slug>/index.html` מתבניות. `scripts/validate.py` אוכף ייחודיות פרשות ושלמות תוכן. אין framework, אין תלות חיצונית מלבד שני גופני Google.

**Tech Stack:** HTML/CSS/JS ונילה, Python 3 (stdlib בלבד) לסקריפטים, headless Chrome לאימות, git + GitHub Pages לפרסום.

**Working directory לכל המשימות:** `/Users/marketing/Movies/CapCut/User Data/Projects/שיעורים הרב אליהו/parasha-magazine`
**תיקיית המקורות:** `/Users/marketing/Movies/CapCut/User Data/Projects/שיעורים הרב אליהו` (להלן `$SRC`)

---

### Task 1: שלד הפרויקט ומניפסט הגיליונות

**Files:**
- Create: `data/issues.json`
- Create: `.gitignore`

- [ ] **Step 1: צור .gitignore**

```
.DS_Store
__pycache__/
*.pyc
```

- [ ] **Step 2: צור את data/issues.json**

הרשימה המלאה, ממוינת בסדר קריאת התורה (מועדים משובצים כרונולוגית). שדות `standfirst` יתמלאו ב-Task 3-4; כרגע `""`. שני גיליונות עם `parasha: "?"` יזוהו ב-Task 4 — **חובה לעדכן לפני validate**.

```json
{
  "siteName": "שיעורי הרב אליהו · פרשת השבוע",
  "issues": [
    {"slug": "bereshit", "parasha": "בראשית", "book": "בראשית", "order": 1, "title": "לא טוב היות האדם לבדו: מדוע זוגיות היא התרופה לסכנה הגדולה מכולן", "standfirst": "", "source": "pdf:בראשית/_לא טוב היות האדם לבדו__ מדוע זוגיות היא התרופה לסכנה הגדולה מכולן (4) 2.pdf"},
    {"slug": "noach", "parasha": "נח", "book": "בראשית", "order": 2, "title": "", "standfirst": "", "source": "pdf:בראשית/פרשת נח (שם קובץ מקודד URL — לאתר עם glob נח*)"},
    {"slug": "lech-lecha", "parasha": "לך לך", "book": "בראשית", "order": 3, "title": "כיצד הירידה הגדולה ביותר היא בעצם העלייה אל תוך עצמך", "standfirst": "", "source": "pdf:בראשית/לך לך_ כיצד הירידה הגדולה ביותר היא בעצם העלייה אל תוך עצמך - גרסה סופית 3.pdf"},
    {"slug": "toldot", "parasha": "תולדות", "book": "בראשית", "order": 6, "title": "האמת שמאחורי השקר: למה יצחק רצה לברך את עשיו", "standfirst": "", "source": "pdf:בראשית/האמת שמאחורי השקר_ למה יצחק רצה לברך את עשיו (3) 2.pdf"},
    {"slug": "vayishlach", "parasha": "וישלח", "book": "בראשית", "order": 8, "title": "", "standfirst": "", "source": "pdf:בראשית/פרשת וישלח מבוסס שיעור של הרב אליהו כהן שליט״א  (5) 2.pdf"},
    {"slug": "vayeshev", "parasha": "וישב", "book": "בראשית", "order": 9, "title": "", "standfirst": "", "source": "pdf:בראשית/פרשת וישב - גרסה מלאה וסופית 2.pdf"},
    {"slug": "miketz", "parasha": "מקץ", "book": "בראשית", "order": 10, "title": "", "standfirst": "", "source": "pdf:בראשית/2פרשת מקץ - סופי ומתוקן 2.pdf"},
    {"slug": "unknown-a", "parasha": "?", "book": "?", "order": 0, "title": "כוחה של תודה, סוד השאיפה ומה שביניהם", "standfirst": "", "source": "pdf:בראשית/כוחה של תודה, סוד השאיפה ומה שביניהם  2.pdf"},
    {"slug": "unknown-b", "parasha": "?", "book": "?", "order": 0, "title": "לשמור את הראש מעל המים", "standfirst": "", "source": "pdf:בראשית/לשמור את הראש מעל המים - עלון שבתt1 2.pdf"},
    {"slug": "bo", "parasha": "בא", "book": "שמות", "order": 15, "title": "בוא בעל הברכות", "standfirst": "", "source": "pdf:בראשית/בוא בעל הברכות (שם קובץ מקודד URL — לאתר עם glob)"},
    {"slug": "vayikra", "parasha": "ויקרא", "book": "ויקרא", "order": 24, "title": "אורות של תוהו בכלים של תיקון: סוד הענווה והגעגוע שמביאים את הגאולה", "standfirst": "", "source": "html:vikra3_print.html"},
    {"slug": "shemini", "parasha": "שמיני", "book": "ויקרא", "order": 26, "title": "לחיות את החיים שלך", "standfirst": "", "source": "html:shemini_print.html"},
    {"slug": "tazria-metzora", "parasha": "תזריע־מצורע", "book": "ויקרא", "order": 27, "title": "אחרון בבריאה, ראשון במעלה: סוד השבירה של הטבע האנושי", "standfirst": "", "source": "html:tazria_metzora_print.html"},
    {"slug": "acharei-mot-kedoshim", "parasha": "אחרי מות־קדושים", "book": "ויקרא", "order": 29, "title": "אלוקים בתוך השגרה", "standfirst": "", "source": "html:acharei_mot_kedoshim_print.html"},
    {"slug": "emor", "parasha": "אמור", "book": "ויקרא", "order": 31, "title": "לצאת מהמשמר", "standfirst": "", "source": "html:emor_print.html"},
    {"slug": "bamidbar", "parasha": "במדבר", "book": "במדבר", "order": 34, "title": "לספור את היהודי במדבר", "standfirst": "", "source": "html:לספור את היהודי במדבר - עלון שבת.html"},
    {"slug": "shavuot", "parasha": "שבועות", "book": "מועדים", "order": 35, "title": "סוד ההמתנה: המסע ממצרים אל מתן תורה", "standfirst": "", "source": "html:סוד ההמתנה - עלון שבת.html"},
    {"slug": "behaalotcha", "parasha": "בהעלותך", "book": "במדבר", "order": 36, "title": "מאחורי הקלעים של ההשגחה", "standfirst": "", "source": "html:מאחורי-הקלעים-של-ההשגחה.html"},
    {"slug": "shelach", "parasha": "שלח לך", "book": "במדבר", "order": 37, "title": "הסיפור שמאחורי הסיפור", "standfirst": "", "source": "html:עלון_שלח_לך_הסיפור_שמאחורי_הסיפור.html"},
    {"slug": "korach", "parasha": "קורח", "book": "במדבר", "order": 38, "title": "להסכים לא להבין", "standfirst": "", "source": "html:עלון פרשת קורח - להסכים לא להבין.html"},
    {"slug": "chukat", "parasha": "חוקת", "book": "במדבר", "order": 39, "title": "להביט אל הנחש", "standfirst": "", "source": "html:עלון_להביט_אל_הנחש_חוקת.html"},
    {"slug": "balak", "parasha": "בלק", "book": "במדבר", "order": 40, "title": "סוד השפע, השמחה והחיים בהווה", "standfirst": "", "source": "html:עלון-בלק-סוד-השפע.html"},
    {"slug": "pinchas", "parasha": "פנחס", "book": "במדבר", "order": 41, "title": "כוחו של כישלון", "standfirst": "", "source": "html:עלון-פנחס-כוחו-של-כישלון.html"},
    {"slug": "matot-masei", "parasha": "מטות־מסעי", "book": "במדבר", "order": 42, "title": "מסע חיינו: החנייה בידי שמיים – המסע בידיים שלנו", "standfirst": "", "source": "html:עלון מטות מסעי - מסע חיינו.html", "latest": true}
  ]
}
```

הערות מחייבות: `title` ריק = להשלים מ-h1 של המקור בזמן ההמרה. `youtubeId`, `hebrewDate`, `readingMinutes` לא במניפסט — `readingMinutes` מחושב ב-build; `youtubeId` יתווסף בשלב ב' רק לגיליונות שיש להם; `hebrewDate` יתווסף רק לגיליונות חדשים מכאן והלאה (לישנים אין תאריך אמין).

- [ ] **Step 3: Commit**

```bash
git add -A && git commit -m "שלד: מניפסט 24 גיליונות"
```

---

### Task 2: סקריפט חילוץ מ-HTML — 14 הגיליונות המוכנים

**Files:**
- Create: `scripts/extract_html.py`
- Create: `content/<slug>.html` × 14 (תוצרים)

- [ ] **Step 1: כתוב את scripts/extract_html.py**

```python
#!/usr/bin/env python3
"""חילוץ תוכן מעלוני הדפוס (HTML) לפרגמנט תוכן נקי.
שימוש: python3 scripts/extract_html.py "<source.html>" content/<slug>.html
"""
import re, sys, html

def extract(src_path, out_path):
    raw = open(src_path, encoding='utf-8').read()
    cols = re.findall(r'<div class="cols">(.*?)</div>\s*<div class="foot">', raw, re.S)
    if not cols:
        sys.exit(f"ERROR: no .cols found in {src_path}")
    body = "\n".join(cols)
    body = re.sub(r'<h3(\s[^>]*)?>', '<h2>', body).replace('</h3>', '</h2>')
    body = re.sub(r'<div class="inset">(.*?)</div>', r'<aside class="story">\1</aside>', body, flags=re.S)
    body = re.sub(r'<div class="closer">(.*?)</div>', r'<p class="closing">\1</p>', body, flags=re.S)
    body = re.sub(r'<p class="opener">', '<p>', body)
    body = re.sub(r'\sstyle="[^"]*"', '', body)
    body = re.sub(r'\n{3,}', '\n\n', body).strip()
    open(out_path, 'w', encoding='utf-8').write(body + "\n")
    words = len(re.sub(r'<[^>]+>', ' ', body).split())
    print(f"OK {out_path}: {words} words")

if __name__ == '__main__':
    extract(sys.argv[1], sys.argv[2])
```

- [ ] **Step 2: הרץ על גיליון אחד ובדוק ידנית**

```bash
mkdir -p content
python3 scripts/extract_html.py "../עלון מטות מסעי - מסע חיינו.html" content/matot-masei.html
head -5 content/matot-masei.html
```
Expected: `OK content/matot-masei.html: ~2000 words`, והקובץ נפתח ב-`<h2>` או `<p>` בלי שאריות style/banner.

- [ ] **Step 3: הרץ על כל 14 המקורות לפי עמודת source במניפסט**

לולאה על הרשומות עם `source: "html:*"`. אחרי כל הרצה ודא פלט OK. אם מקור נכשל (מבנה שונה) — פתח את קובץ המקור, מצא את מחלקת התוכן בפועל ותקן את החילוץ נקודתית (לא לדלג על גיליון).

- [ ] **Step 4: אימות שלמות מילים מול המקור**

```bash
python3 - <<'EOF'
import re, json
def words(p):
    t = re.sub(r'<script.*?</script>|<style.*?</style>', ' ', open(p, encoding='utf-8').read(), flags=re.S)
    return len(re.sub(r'<[^>]+>', ' ', t).split())
data = json.load(open('data/issues.json'))
for i in data['issues']:
    if i['source'].startswith('html:'):
        src = '../' + i['source'][5:]
        frag = f"content/{i['slug']}.html"
        ws, wf = words(src), words(frag)
        status = 'OK' if wf >= ws * 0.85 else 'FAIL'
        print(status, i['slug'], ws, '->', wf)
EOF
```
Expected: כל השורות OK (הפרגמנט מכיל פחות מילים כי הוסרו כותרת/פוטר/באנר — לכן סף 85%; פער גדול מזה = תוכן אבד, לתקן לפני המשך).

- [ ] **Step 5: Commit**

```bash
git add -A && git commit -m "חילוץ תוכן 14 גיליונות HTML"
```

---

### Task 3: עריכת מגזין ל-14 הגיליונות (סטנדפירסט, מרקר, ציטוט ענק)

**Files:**
- Modify: `content/<slug>.html` × 14
- Modify: `data/issues.json` (מילוי standfirst)

עבודה עריכתית לכל גיליון, ללא שינוי מילה בתוכן. כללי העריכה:

1. **סטנדפירסט** — משפט-שניים שמזקקים את רעיון הכתבה, מנוסחים מחדש (זה הטקסט היחיד שנכתב, לא מצוטט). נכתב ל-issues.json בשדה standfirst. דוגמה למטות־מסעי: `"למה התורה מונה את המסעות ולא את החניות? על היסוד שמבדיל בין מה שנקבע משמיים ובין מה שבידיים שלנו"`.
2. **3–4 הדגשות מרקר** — עטוף משפט שלם וחזק ב-`<mark>...</mark>`. לבחור משפטי מפתח רעיוניים (לא פתיחי סיפור). פרוס לאורך הכתבה — אחת בשליש הראשון, אחת באמצע, אחת לקראת סוף.
3. **1–2 ציטוטי ענק** — שכפל (לא הזז!) משפט עוצמתי כ-`<blockquote class="pull">…</blockquote>` בין פסקאות, במרחק של לפחות 4 פסקאות מהמופע המקורי שלו.
4. `<strong>` קיימים נשמרים כמו שהם.

- [ ] **Step 1-14: ערוך גיליון-גיליון** (קרא את הפרגמנט במלואו, החל את 4 הכללים, שמור)

- [ ] **Step 15: ודא שאין פרגמנט שנשאר בלי עריכה**

```bash
for f in content/*.html; do
  m=$(grep -c '<mark>' "$f"); p=$(grep -c 'class="pull"' "$f")
  echo "$f marks=$m pulls=$p"
done
```
Expected: לכל קובץ marks בין 3 ל-4 ו-pulls בין 1 ל-2.

- [ ] **Step 16: Commit**

```bash
git add -A && git commit -m "עריכת מגזין: מרקר, ציטוטים, סטנדפירסט ל-14 גיליונות"
```

---

### Task 4: המרת 10 עלוני ה-PDF של בראשית

**Files:**
- Create: `content/<slug>.html` × 10
- Modify: `data/issues.json` (זיהוי 2 הפרשות החסרות, מילוי title/standfirst ריקים, תיקון slugs)

- [ ] **Step 1: חלץ טקסט גולמי מכל PDF**

```bash
mkdir -p raw_pdf
cd "../בראשית" && for f in *.pdf; do
  python3 -c "
from pypdf import PdfReader
import sys
r = PdfReader(sys.argv[1])
print('\n'.join((p.extract_text() or '') for p in r.pages))
" "$f" > "../parasha-magazine/raw_pdf/$f.txt" 2>/dev/null && echo "OK $f"
done
```
Expected: 11 קבצי txt (וישב פעמיים — משתמשים רק ב"גרסה מלאה וסופית"). אם pypdf חסר: `pip3 install pypdf`.

- [ ] **Step 2: זהה את הפרשות של unknown-a ו-unknown-b**

קרא את פתיחת הטקסט של "כוחה של תודה" ו"לשמור את הראש מעל המים" — הפרשה כתובה בכותרת המשנה ("מתוך שיעורו של... בפרשת X"). עדכן ב-issues.json: slug אמיתי (לפי טבלת התעתיק: וירא=vayera, חיי שרה=chayei-sarah, ויצא=vayetze, ויגש=vayigash, ויחי=vayechi, שמות=shemot, וארא=vaera, בשלח=beshalach, יתרו=yitro), parasha, book, order (מספר הפרשה בתורה). **אם מתגלה שפרשה כבר קיימת במניפסט — עצור ודווח למשתמש במקום להמשיך (כלל הכפילויות).**

- [ ] **Step 3-12: המר גיליון-גיליון לפרגמנט ערוך**

לכל PDF (קרא את raw_pdf/<file>.txt במלואו):
1. שחזר פסקאות וכותרות ביניים מהטקסט הגולמי (שורות קצרות בולטות = h2). תקן סוגריים הפוכים `)טקסט(` → `(טקסט)` ומילים שנדבקו — אותם באגים של חילוץ PDF שתוקנו בעלון מטות־מסעי.
2. בנה `content/<slug>.html` באותו מבנה: `<p>`, `<h2>`, `<aside class="story">` לסיפורים/משלים, `<p class="closing">` לפסקת הסיום.
3. החל את 4 כללי העריכה מ-Task 3 (סטנדפירסט ל-json, מרקר, ציטוט ענק).
4. השלם title ריק במניפסט מכותרת ה-PDF.
5. אמת: `python3 -c` השוואת ספירת מילים גולמי מול פרגמנט, סף 90% (בפרגמנט אין כותרת/הקדשות).

- [ ] **Step 13: הסר את raw_pdf מהמעקב**

```bash
echo "raw_pdf/" >> .gitignore
```

- [ ] **Step 14: Commit**

```bash
git add -A && git commit -m "המרה ועריכה: 10 גיליונות בראשית מ-PDF"
```

---

### Task 5: מערכת העיצוב — assets/style.css

**Files:**
- Create: `assets/style.css`

לפני כתיבת ה-CSS טען את הסקיל `frontend-design:frontend-design` ליישום מוקפד של הקו.

- [ ] **Step 1: כתוב את הבסיס — טוקנים, טיפוגרפיה, RTL**

```css
:root {
  --paper: #FFFFFF; --paper-warm: #FAF9F7;
  --ink: #111111; --ink-soft: #555555; --ink-faint: #999999;
  --clay: #C6402E; --marker: #FFE86B;
  --serif: 'Frank Ruhl Libre', 'David', serif;
  --sans: 'Heebo', sans-serif;
  --measure: 34rem;
}
* { box-sizing: border-box; margin: 0; padding: 0; }
html { scroll-behavior: smooth; }
body { background: var(--paper); color: var(--ink); font-family: var(--serif); }
.article-body { font-size: 1.25rem; line-height: 1.85; max-width: var(--measure); margin-inline: auto; padding-inline: 1.25rem; }
.article-body p { margin-bottom: 1.4em; }
.article-body h2 { font-family: var(--sans); font-weight: 700; font-size: 1.05rem; letter-spacing: 0.02em; color: var(--clay); margin: 2.8em 0 1em; }
mark { background: linear-gradient(to left, var(--marker), var(--marker)) no-repeat right / 0% 88%; transition: background-size 0.9s ease; padding: 0 0.1em; }
mark.lit { background-size: 100% 88%; }
@media (prefers-reduced-motion: reduce) { mark { background-size: 100% 88%; transition: none; } }
blockquote.pull { font-weight: 700; font-size: 1.6rem; line-height: 1.4; text-align: center; border-top: 3px solid var(--ink); padding: 1em 0.5em 0; margin: 2.5em auto; max-width: 26rem; }
aside.story { border-inline-start: 3px solid var(--clay); padding: 0.2em 1em 0.2em 0; margin: 2em 0; }
p.closing { font-family: var(--sans); font-weight: 500; background: var(--paper-warm); padding: 1.2em; margin-top: 3em; }
```

- [ ] **Step 2: הוסף רכיבי עמוד** — masthead (שם האתר בין שני קווי דיו 1px, ממורכז), hero השער (קיקר חמרה → h1 בגודל `clamp(2.1rem, 9vw, 3.4rem)` משקל 900 → סטנדפירסט → שורת "לקריאה · X דקות"), האות הענקית (`.giant-letter`: absolute מאחורי ה-hero, `font-size: 55vw`, `-webkit-text-stroke: 1.5px var(--clay)`, `color: transparent`, `opacity: 0.35`, `z-index: -1`, `user-select: none`, `aria-hidden`), ארכיון (כותרות ספר באותיות מרווחות עם קו תחתון דיו, שורת גיליון: מספר גימטריה גדול בחמרה + פרשה קטנה + כותרת סריפית), פס התקדמות (`position: fixed; top: 0; height: 3px; background: var(--clay)`), סרגל צף תחתון לעמוד קריאה (מופיע אחרי גלילה: חזרה · א־/א+ · שיתוף), ניווט קודם/הבא בסוף כתבה, ומשבצת הנגן העתידית (`--youtube-slot`: אם `youtubeId` קיים — iframe; אחרת לא מרונדר כלום).

- [ ] **Step 3: בדיקת עשן חזותית** — פתח קובץ בדיקה סטטי עם הרכיבים בדפדפן headless, צלם, ובדוק: אין גלילה אופקית ב-375px, ניגודיות טקסט תקינה, האות הענקית לא מסתירה טקסט.

- [ ] **Step 4: Commit**

```bash
git add assets/style.css && git commit -m "מערכת עיצוב: דיו על נייר"
```

---

### Task 6: תבניות + סקריפט build

**Files:**
- Create: `templates/issue.html`, `templates/index.html`
- Create: `scripts/build.py`

- [ ] **Step 1: כתוב templates/issue.html**

תבנית עם placeholders בסגנון `{title}`. חובה לכלול: `<html lang="he" dir="rtl">`, viewport, `<title>{title} · {siteName}</title>`, OG tags לשיתוף וואטסאפ (`og:title`, `og:description` = standfirst, `og:type=article`), favicon SVG inline (אות ש בחמרה), preconnect + גופנים (Frank Ruhl Libre 400,500,700,900 + Heebo 400,500,700), `../../assets/style.css`, פס התקדמות, masthead מקושר לשער (`../../index.html`), header כתבה (קיקר פרשה + גיליון בגימטריה, h1, standfirst, מטא זמן קריאה, `.giant-letter` עם `{parashaLetter}`), `<main class="article-body">{content}</main>`, משבצת נגן `{youtubeSlot}`, ניווט `{prevLink}/{nextLink}`, סרגל צף, `../../assets/app.js`.

- [ ] **Step 2: כתוב templates/index.html**

masthead גדול, hero של הגיליון עם `latest: true` (קיקר, כותרת ענקית מקושרת, סטנדפירסט, לקריאה · X דקות, אות ענקית), ואחריו `{archive}` — הארכיון המלא מקובץ לפי ספר בסדר בראשית→שמות→ויקרא→במדבר→דברים→מועדים, בתוך כל ספר לפי `order` עולה. הגיליון האחרון מסומן גם בארכיון.

- [ ] **Step 3: כתוב scripts/build.py**

```python
#!/usr/bin/env python3
"""מרנדר index.html + issues/<slug>/index.html מהמניפסט, התבניות והפרגמנטים."""
import json, re, os, shutil

G = ['', 'א','ב','ג','ד','ה','ו','ז','ח','ט']
def gematria(n):
    tens = ['', 'י','כ','ל','מ','נ','ס','ע','פ','צ']
    if n == 15: return 'ט״ו'
    if n == 16: return 'ט״ז'
    t, u = divmod(n, 10)
    s = tens[t] + G[u]
    return s[:-1] + '״' + s[-1] if len(s) > 1 else s + '׳'

def words(html_text):
    return len(re.sub(r'<[^>]+>', ' ', html_text).split())

data = json.load(open('data/issues.json', encoding='utf-8'))
issues = sorted(data['issues'], key=lambda i: i['order'])
tpl_issue = open('templates/issue.html', encoding='utf-8').read()
tpl_index = open('templates/index.html', encoding='utf-8').read()

for n, i in enumerate(issues, 1):
    i['number'] = gematria(n)
    i['content'] = open(f"content/{i['slug']}.html", encoding='utf-8').read()
    body_words = words(re.sub(r'<blockquote class="pull">.*?</blockquote>', '', i['content'], flags=re.S))
    i['readingMinutes'] = max(1, round(body_words / 200))

for idx, i in enumerate(issues):
    prev_i = issues[idx-1] if idx > 0 else None
    next_i = issues[idx+1] if idx < len(issues)-1 else None
    os.makedirs(f"issues/{i['slug']}", exist_ok=True)
    yt = i.get('youtubeId')
    page = tpl_issue
    fills = {
      'title': i['title'], 'siteName': data['siteName'], 'standfirst': i['standfirst'],
      'parasha': i['parasha'], 'number': i['number'], 'minutes': str(i['readingMinutes']),
      'parashaLetter': i['parasha'][0], 'content': i['content'],
      'youtubeSlot': f'<div class="player"><iframe loading="lazy" src="https://www.youtube.com/embed/{yt}" title="השיעור המלא" allowfullscreen></iframe></div>' if yt else '',
      'prevLink': f'<a class="nav-prev" href="../{prev_i["slug"]}/">→ {prev_i["parasha"]}</a>' if prev_i else '<span></span>',
      'nextLink': f'<a class="nav-next" href="../{next_i["slug"]}/">{next_i["parasha"]} ←</a>' if next_i else '<span></span>',
    }
    for k, v in fills.items():
        page = page.replace('{' + k + '}', v)
    open(f"issues/{i['slug']}/index.html", 'w', encoding='utf-8').write(page)

latest = next(i for i in issues if i.get('latest'))
books = ['בראשית','שמות','ויקרא','במדבר','דברים','מועדים']
arch = []
for b in books:
    group = [i for i in issues if i['book'] == b]
    if not group: continue
    arch.append(f'<h3 class="book">{b}</h3>')
    for i in group:
        cur = ' aria-current="page"' if i.get('latest') else ''
        arch.append(f'<a class="toc-row" href="issues/{i["slug"]}/"{cur}><span class="toc-num">{i["number"]}</span><span class="toc-parasha">{i["parasha"]}</span><span class="toc-title">{i["title"]}</span></a>')
page = tpl_index
for k, v in {'siteName': data['siteName'], 'title': latest['title'], 'standfirst': latest['standfirst'],
             'parasha': latest['parasha'], 'number': latest['number'], 'minutes': str(latest['readingMinutes']),
             'parashaLetter': latest['parasha'][0], 'slug': latest['slug'], 'archive': '\n'.join(arch)}.items():
    page = page.replace('{' + k + '}', v)
open('index.html', 'w', encoding='utf-8').write(page)
print(f"built {len(issues)} issues + index")
```

- [ ] **Step 4: הרץ build ובדוק**

```bash
python3 scripts/build.py && ls issues | wc -l
```
Expected: `built 24 issues + index`, ‏24 תיקיות. פתח `issues/matot-masei/index.html` וודא שאין `{placeholder}` שלא הוחלף: `grep -rn '{[a-zA-Z]*}' index.html issues/ | grep -v '.css'` → ריק.

- [ ] **Step 5: Commit**

```bash
git add -A && git commit -m "תבניות + build: 24 עמודי גיליון ושער"
```

---

### Task 7: אינטראקציות — assets/app.js

**Files:**
- Create: `assets/app.js`

- [ ] **Step 1: כתוב את הקובץ**

```javascript
(function () {
  var bar = document.querySelector('.progress');
  if (bar) {
    addEventListener('scroll', function () {
      var h = document.documentElement;
      bar.style.width = (h.scrollTop / (h.scrollHeight - h.clientHeight) * 100) + '%';
    }, { passive: true });
  }
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('lit'); io.unobserve(e.target); } });
    }, { threshold: 1 });
    document.querySelectorAll('mark').forEach(function (m) { io.observe(m); });
  } else {
    document.querySelectorAll('mark').forEach(function (m) { m.classList.add('lit'); });
  }
  var body = document.querySelector('.article-body');
  if (body) {
    var size = +(localStorage.getItem('fs') || 0);
    var apply = function () { body.style.fontSize = (1.25 + size * 0.125) + 'rem'; };
    apply();
    document.querySelectorAll('[data-fs]').forEach(function (b) {
      b.addEventListener('click', function () {
        size = Math.max(-1, Math.min(3, size + +b.dataset.fs));
        localStorage.setItem('fs', size); apply();
      });
    });
    var toolbar = document.querySelector('.toolbar');
    if (toolbar) addEventListener('scroll', function () {
      toolbar.classList.toggle('visible', scrollY > 400);
    }, { passive: true });
  }
  var share = document.querySelector('[data-share]');
  if (share) share.addEventListener('click', function () {
    var u = 'https://wa.me/?text=' + encodeURIComponent(document.title + '\n' + location.href);
    open(u, '_blank', 'noopener');
  });
})();
```

- [ ] **Step 2: ודא שהתבניות מכילות את ה-hooks** — `.progress`, `[data-fs="1"]`, `[data-fs="-1"]`, `[data-share]`, `.toolbar`. אם חסר — הוסף לתבנית והרץ build מחדש.

- [ ] **Step 3: Commit**

```bash
git add -A && git commit -m "אינטראקציות: התקדמות, גודל גופן, מרקר חי, שיתוף"
```

---

### Task 8: ולידציה — scripts/validate.py

**Files:**
- Create: `scripts/validate.py`

- [ ] **Step 1: כתוב את הסקריפט**

```python
#!/usr/bin/env python3
"""אוכף את חוקי הספק: ייחודיות, שלמות, קישורים. יציאה 1 = כשל."""
import json, os, re, sys

fails = []
data = json.load(open('data/issues.json', encoding='utf-8'))
issues = data['issues']

slugs = [i['slug'] for i in issues]
parshiot = [i['parasha'] for i in issues]
if len(set(slugs)) != len(slugs): fails.append('slug כפול: ' + str([s for s in slugs if slugs.count(s) > 1]))
if len(set(parshiot)) != len(parshiot): fails.append('פרשה כפולה: ' + str([p for p in parshiot if parshiot.count(p) > 1]))
if '?' in parshiot: fails.append('פרשה לא מזוהה (?) במניפסט')
if sum(1 for i in issues if i.get('latest')) != 1: fails.append('חייב להיות בדיוק גיליון אחד עם latest')

for i in issues:
    frag = f"content/{i['slug']}.html"
    if not os.path.exists(frag): fails.append(f'חסר פרגמנט: {frag}'); continue
    c = open(frag, encoding='utf-8').read()
    marks, pulls = c.count('<mark>'), c.count('class="pull"')
    if not (3 <= marks <= 4): fails.append(f'{i["slug"]}: {marks} הדגשות מרקר (צריך 3-4)')
    if not (1 <= pulls <= 2): fails.append(f'{i["slug"]}: {pulls} ציטוטי ענק (צריך 1-2)')
    if not i['title']: fails.append(f'{i["slug"]}: title ריק')
    if not i['standfirst']: fails.append(f'{i["slug"]}: standfirst ריק')
    if not os.path.exists(f"issues/{i['slug']}/index.html"): fails.append(f'{i["slug"]}: עמוד לא נבנה')

idx = open('index.html', encoding='utf-8').read() if os.path.exists('index.html') else ''
for i in issues:
    if f'issues/{i["slug"]}/' not in idx: fails.append(f'{i["slug"]}: לא מופיע בארכיון בשער')

print('\n'.join(fails) if fails else f'VALID: {len(issues)} issues')
sys.exit(1 if fails else 0)
```

- [ ] **Step 2: הרץ**

```bash
python3 scripts/validate.py
```
Expected: `VALID: 24 issues`. כל כשל — לתקן ולהריץ שוב עד ירוק.

- [ ] **Step 3: Commit**

```bash
git add -A && git commit -m "ולידציה: ייחודיות פרשות ושלמות תוכן"
```

---

### Task 9: אימות חזותי מלא בדפדפן

- [ ] **Step 1: הרם שרת מקומי** — `python3 -m http.server 8111` ברקע מתיקיית הפרויקט.

- [ ] **Step 2: בדוק במובייל (375px) עם headless Chrome** את השער + 3 עמודי גיליון (מטות־מסעי, ויקרא, אחד מבראשית): צלם מסך מלא, בדוק console errors (צריך אפס), ודא שאין overflow אופקי (`document.documentElement.scrollWidth <= 375`).

- [ ] **Step 3: בדוק אינטראקציות ב-eval** — גלילה מציגה progress > 0, קליק א+ מגדיל font-size, מרקר מקבל class lit אחרי גלילה אליו.

- [ ] **Step 4: בדוק גם ב-1280px** — השער והכתבה מרווחים יפה, הטור לא נמתח מעבר ל-measure.

- [ ] **Step 5: תקן כל ממצא, הרץ build+validate שוב, צלם צילומי מסך סופיים למשתמש, Commit**

```bash
git add -A && git commit -m "ליטושים אחרי אימות חזותי"
```

---

### Task 10: פרסום ל-GitHub Pages

- [ ] **Step 1: ודא ש-gh זמין** — `which gh || brew install gh`. אם brew איטי/נכשל — בקש מהמשתמש ליצור ריפו ידנית ולמסור URL, והמשך מ-Step 4.

- [ ] **Step 2: התחברות (דורש את המשתמש בדפדפן)** — `gh auth login --web --git-protocol https`. עצור והנחה את המשתמש לאשר בדפדפן.

- [ ] **Step 3: צור ריפו ודחוף**

```bash
gh repo create parasha-magazine --public --source=. --push
```

- [ ] **Step 4: הפעל Pages**

```bash
gh api repos/{owner}/parasha-magazine/pages -X POST -f 'source[branch]=main' -f 'source[path]=/' 2>/dev/null || gh api repos/{owner}/parasha-magazine/pages -X PUT -f 'source[branch]=main' -f 'source[path]=/'
```

- [ ] **Step 5: אמת שהאתר חי**

```bash
sleep 90 && curl -sI "https://$(gh api user -q .login).github.io/parasha-magazine/" | head -1
```
Expected: `HTTP/2 200`. פתח את הקישור בדפדפן של המשתמש ומסור לו אותו.

- [ ] **Step 6: שמור זיכרון** — עדכן את קבצי הזיכרון: קיום הפרויקט, מיקומו, הריפו, ותהליך העדכון השבועי (3 צעדים).
