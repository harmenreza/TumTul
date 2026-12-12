"""Single source for the version strings shown on built pages.
KB version: the file KB_VERSION at the repository root (bump it with every KB release, and note it in CHANGELOG).
Schema version: read from the title of schema/kb-schema.json ("... — v1.2.0")."""
import json, pathlib, re
ROOT = pathlib.Path(__file__).resolve().parent.parent

def kb_version():
    v = (ROOT / "KB_VERSION").read_text(encoding="utf-8").strip()
    assert re.fullmatch(r"\d+\.\d+\.\d+", v), f"KB_VERSION is not MAJOR.MINOR.PATCH: {v!r}"
    return v

def schema_version():
    title = json.loads((ROOT / "schema/kb-schema.json").read_text(encoding="utf-8"))["title"]
    m = re.search(r"v(\d+\.\d+\.\d+)\s*$", title)
    assert m, f"no version at the end of the schema title: {title!r}"
    return m.group(1)
