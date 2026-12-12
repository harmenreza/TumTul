#!/usr/bin/env python3
"""Build the practice-case reading form (web/form.html) from web/form_template.html.

Embeds data/features.json (same codes and labels as the app) and the entity list (id, names only),
so the form's options always match the knowledge base. Run after any change to features or entities.
"""
import json, pathlib, glob

ROOT = pathlib.Path(__file__).resolve().parent.parent
feat = json.loads((ROOT / "data/features.json").read_text(encoding="utf-8"))
ents = []
for p in sorted(glob.glob(str(ROOT / "data/entities/*.json"))):
    e = json.loads(pathlib.Path(p).read_text(encoding="utf-8"))
    ents.append({"id": e["id"], "name_en": e["name_en"], "name_id": e["name_id"]})
ents.sort(key=lambda e: e["name_en"].lower())
kb = {"features_version": feat.get("version", feat.get("features_version", "?")), "features": feat["features"], "entities": ents}
tpl = (ROOT / "web/form_template.html").read_text(encoding="utf-8")
assert tpl.count("/*__KB__*/") == 1
out = tpl.replace("/*__KB__*/", json.dumps(kb, ensure_ascii=False).replace("</", "<\\/"))
(ROOT / "web/form.html").write_text(out, encoding="utf-8")
print(f"web/form.html written: {len(out)//1024} KB, {len(feat['features'])} features (v{kb['features_version']}), {len(ents)} entities")
