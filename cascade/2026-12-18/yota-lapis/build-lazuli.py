#!/usr/bin/env python3
"""Build lazuli-jesus-sitting-v0.1.html — Lazuli — Jesus sitting down, staged.
Kit-true per KIT-PRACTICE: pinned Storeybrook v1.1.0 snapshot inlined
(tokens whole; bundle.css sections by anchored slice; ensureDefs SVG defs
static; no bundle.js, no @import). Scene hand-made in lazuli-template.html.
Re-running reproduces the file byte-for-byte."""
import re, pathlib

HERE = pathlib.Path.home() / "workspace/yota-lapis"
KIT = pathlib.Path.home() / "workspace/storeybrook"

tokens = (KIT / "project/tokens.css").read_text()
bundle = (KIT / "project/components/bundle.css").read_text()
bundle_js = (KIT / "project/components/bundle.js").read_text()

def slice_between(text, start, end):
    i = text.index(start)
    j = text.index(end, i) if end else len(text)
    return text[i:j].rstrip() + "\n"

sections = [
    ("look hooks, base, focus", "/* ---------- the look hooks ---------- */", "/* ---------- washes"),
    ("washes + sun", "/* ---------- washes", "/* ---------- sheets"),
    ("sheets", "/* ---------- sheets", "/* ---------- buttons"),
    ("buttons + the wax seal", "/* ---------- buttons ---------- */", "/* ---------- pages and spreads"),
    ("chip (anchored)", ".sb-chip {", '[data-theme="inkblot"] .sb-chip { background: #fff; box-shadow: inset 0 0 0 1px #000; color: #000; }'),
    ("narration and talk (caption, balloon)", "/* ---------- narration and talk ---------- */", "/* ---------- the brook"),
    ("reduced motion and e-ink", "/* ---------- reduced motion and e-ink ---------- */", None),
]
parts = ["/* ===== KIT SNAPSHOT: project/tokens.css (whole file) ===== */\n" + tokens.rstrip()]
for name, a, b in sections:
    css = slice_between(bundle, a, b)
    if name.startswith("chip"):
        css += '[data-theme="inkblot"] .sb-chip { background: #fff; box-shadow: inset 0 0 0 1px #000; color: #000; }\n'
    parts.append(f"/* ===== KIT SNAPSHOT: components/bundle.css — {name} ===== */\n" + css)
kit_css = "\n".join(parts)
assert "@import" not in kit_css and "fonts.googleapis.com" not in kit_css

seg = bundle_js[bundle_js.index("s.innerHTML ="):bundle_js.index("d.body.insertBefore")]
defs_html = "".join(re.findall(r"'([^']*)'", seg))
for probe in ('id="sb-deckle"', 'id="sb-bleed"'):
    assert probe in defs_html

tpl = (HERE / "lazuli-template.html").read_text()
out = tpl.replace("/*__KIT_CSS__*/", kit_css).replace("<!--__DEFS__-->", defs_html)
assert "__KIT_CSS__" not in out and "__DEFS__" not in out
refs = [r for r in re.findall(r"https?://[^\s\"')]+", out) if "www.w3.org" not in r]
assert not refs, f"external refs found: {refs}"
dest = HERE / "lazuli-jesus-sitting-v0.1.html"
dest.write_text(out)
print(dest, len(out.encode()), "bytes")
