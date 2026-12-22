# -*- coding: utf-8 -*-
"""Check the site before sending it to GitHub:  python _tools/check.py
Reports Japanese text with no EN/KO translation, and links or images that do not exist."""
import glob, os, re, sys
from html.parser import HTMLParser

sys.stdout.reconfigure(encoding="utf-8")
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
os.chdir(ROOT)
norm = lambda t: re.sub(r"\s+", " ", t).strip()
KEYS = {norm(l.split("\t")[0]) for l in open("_tools/i18n.tsv", encoding="utf-8") if l.strip()}
JA = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]")
VOID = {"meta", "link", "img", "br", "hr", "input", "path", "circle", "source"}

class P(HTMLParser):
    def __init__(s, page):
        super().__init__(); s.page, s.stack, s.text, s.files = page, [], set(), set()
    def handle_starttag(s, tag, attrs):
        a = dict(attrs)
        if tag not in VOID: s.stack.append((tag, "data-noi18n" in a))
        for k in ("href", "src", "data-href"):
            v = (a.get(k) or "").split("#")[0].split("?")[0]
            if v and not re.match(r"[a-z]+:|//", v): s.files.add(v)
    def handle_startendtag(s, tag, attrs):
        s.handle_starttag(tag, attrs)
        if tag not in VOID: s.stack.pop()
    def handle_endtag(s, tag):
        while s.stack and s.stack.pop()[0] != tag: pass
    def handle_data(s, d):
        if any(n or t in ("script", "style") for t, n in s.stack): return
        if JA.search(d) and norm(d) not in KEYS: s.text.add(norm(d))

n = 0
for page in ["index.html"] + sorted(glob.glob("service/*.html")):
    p = P(page); p.feed(open(page, encoding="utf-8").read())
    for t in sorted(p.text): n += 1; print("NO TRANSLATION", page, "|", t)
    for f in sorted(p.files):
        if not os.path.exists(os.path.join(os.path.dirname(page), f)): n += 1; print("MISSING FILE", page, "|", f)
print("OK" if not n else "%d thing(s) to look at" % n)
