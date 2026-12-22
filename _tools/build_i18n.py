# -*- coding: utf-8 -*-
"""Rebuild i18n.js from i18n.tsv (columns: Japanese <TAB> English <TAB> Korean).

After changing Japanese text on a page, add or update the matching row in i18n.tsv,
then run:  python build_i18n.py
Rows must match the page text exactly (spaces are collapsed when matching).
"""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
TSV = os.path.join(HERE, "i18n.tsv")
OUT = os.path.join(HERE, "..", "i18n.js")

rows = [l.rstrip("\n").split("\t") for l in open(TSV, encoding="utf-8") if l.strip()]
bad = [r for r in rows if len(r) != 3]
if bad:
    raise SystemExit("Rows without 3 columns: %r" % bad[:3])
D = {r[0]: [r[1], r[2]] for r in rows}

js = open(OUT, encoding="utf-8").read()
js = re.sub(r"var D=\{.*?\};\n", lambda m: "var D=" + json.dumps(D, ensure_ascii=False) + ";\n", js, count=1, flags=re.S)
open(OUT, "w", encoding="utf-8", newline="\n").write(js)
print("i18n.js updated with", len(D), "entries")
