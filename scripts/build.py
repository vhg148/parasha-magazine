#!/usr/bin/env python3
"""מרנדר index.html + issues/<slug>/index.html מהמניפסט, התבניות והפרגמנטים."""
import json, re, os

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
# הארכיון מסודר מהסוף להתחלה: הגיליון החדש ביותר למעלה. מועדים נשאר מקובץ בתחתית.
books = ['דברים','במדבר','ויקרא','שמות','בראשית','מועדים']
arch = []
for b in books:
    group = [i for i in issues if i['book'] == b][::-1]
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
