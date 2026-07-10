#!/usr/bin/env python3
"""אוכף את חוקי הספק: ייחודיות, שלמות, קישורים. יציאה 1 = כשל."""
import json, os, sys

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
