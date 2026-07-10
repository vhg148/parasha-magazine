#!/usr/bin/env python3
"""חילוץ תוכן מעלוני הדפוס (HTML) לפרגמנט תוכן נקי.
שימוש: python3 scripts/extract_html.py "<source.html>" content/<slug>.html
"""
import re, sys

def extract(src_path, out_path):
    raw = open(src_path, encoding='utf-8').read()
    # class="cols" ולעיתים class="cols cols2" / "cols cols-p1" — בכל המקרים עמוד תוכן שאחריו foot
    cols = re.findall(r'<div class="cols[^"]*">(.*?)</div>\s*<div class="foot">', raw, re.S)
    if not cols:
        sys.exit(f"ERROR: no .cols found in {src_path}")
    body = "\n".join(cols)
    body = re.sub(r'<h3(\s[^>]*)?>', '<h2>', body).replace('</h3>', '</h2>')
    body = re.sub(r'<div class="inset">(.*?)</div>', r'<aside class="story">\1</aside>', body, flags=re.S)
    body = re.sub(r'<div class="closer">(.*?)</div>', r'<p class="closing">\1</p>', body, flags=re.S)
    body = re.sub(r'<p class="opener">', '<p>', body)
    body = re.sub(r'\sstyle="[^"]*"', '', body)
    # כותרת "(המשך)" בראש עמוד 2 היא שריד עימוד דפוס — לא תוכן
    body = re.sub(r'<h2>[^<]*<span>\(המשך\)</span>\s*</h2>\s*', '', body)
    body = re.sub(r'\n{3,}', '\n\n', body).strip()
    open(out_path, 'w', encoding='utf-8').write(body + "\n")
    words = len(re.sub(r'<[^>]+>', ' ', body).split())
    print(f"OK {out_path}: {len(cols)} pages, {words} words")

if __name__ == '__main__':
    extract(sys.argv[1], sys.argv[2])
