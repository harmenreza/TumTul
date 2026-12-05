#!/usr/bin/env python3
"""Build the input-screen design mockup: design/mockup_input_template.html -> design/mockup_input.html.
Inlines the feature labels (data/features.json) and the report phrase dictionaries (EK, EK_NEG, EK_AGE, EK_CLIN) copied
from web/template.html, so the mockup shows the real wording. Reads only; the prototype is not touched."""
import json, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
feats = json.loads((ROOT / "data/features.json").read_text(encoding="utf-8"))["features"]
tpl = (ROOT / "web/template.html").read_text(encoding="utf-8")
a, b = tpl.index("  const EK = {"), tpl.index("  const EK_SHORT")
html = (ROOT / "design/mockup_input_template.html").read_text(encoding="utf-8")
assert html.count("/*__F__*/") == 1 and html.count("/*__EK__*/") == 1
html = html.replace("/*__F__*/", json.dumps(feats, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")).replace("/*__EK__*/", tpl[a:b])
(ROOT / "design/mockup_input.html").write_text(html, encoding="utf-8")
print(f"design/mockup_input.html written: {len(html)/1024:.0f} KB")
