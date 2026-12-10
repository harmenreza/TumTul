#!/usr/bin/env python3
"""Run the knowledge base against the coded validation cases.

Reads data/validation/raw/*.json (arrays of coded cases, see docs/validation-brief.md),
checks codes against data/features.json, scores every case with the reference scorer
(tools/score_smoke.py), and writes:
  data/validation/cases_v1.json     merged, validated cases + results
  data/validation/results_v1.md     human-readable table + metrics + failure analysis
Run: python3 tools/validate_cases.py [v1|v2]   (default v1; raw folder raw/ or raw_v2/, outputs *_v1 / *_v2)
"""
import json, pathlib, sys, collections
SET = sys.argv[1] if len(sys.argv) > 1 else "v1"
RAW = "raw" if SET == "v1" else f"raw_{SET}"
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from score_smoke import rank, ENTITIES  # noqa: E402
import os
# Optional: score against a frozen KB snapshot (pre-registered runs) and/or with prevalence priors disabled.
_snap = os.environ.get("KB_SNAPSHOT")
if _snap:
    ENTITIES[:] = json.loads((ROOT / _snap).read_text(encoding="utf-8"))["entities"]
NO_PRIOR = os.environ.get("NO_PRIOR") == "1"
if NO_PRIOR:
    for _e in ENTITIES: _e["base_prior"] = 0
SUFFIX = "_noprior" if NO_PRIOR else ""
EXCLUDE = set(x for x in os.environ.get("EXCLUDE", "").split(",") if x)  # documented eligibility exclusions

F = json.loads((ROOT / "data/features.json").read_text(encoding="utf-8"))["features"]
VALID = {f: {v["code"] for v in s["values"]} for f, s in F.items()}
EIDS = {e["id"]: e for e in ENTITIES}

cases, problems = [], []
for p in sorted((ROOT / "data/validation" / RAW).glob("*.json")):
    try:
        arr = json.loads(p.read_text(encoding="utf-8"))
    except Exception as ex:
        problems.append(f"{p.name}: cannot parse ({ex})"); continue
    for c in arr:
        if c.get("case_id") in EXCLUDE:
            continue
        c["_src"] = p.name
        feats = c.get("features", {})
        for f, v in list(feats.items()):
            if f not in VALID:
                problems.append(f"{c.get('case_id')}: unknown feature '{f}' (dropped)"); feats.pop(f); continue
            vals = v if isinstance(v, list) else [v]
            bad = [x for x in vals if x not in VALID[f]]
            if bad:
                problems.append(f"{c.get('case_id')}: invalid value {bad} for '{f}' (dropped)"); feats.pop(f)
        t = c.get("truth_entity_id", "")
        if not t.startswith("other:") and t not in EIDS:
            problems.append(f"{c.get('case_id')}: unknown truth_entity_id '{t}'")
        cases.append(c)

cases.sort(key=lambda c: c.get("case_id", ""))

rows = []
for c in cases:
    live, excl = rank(c["features"])
    truth = c["truth_entity_id"]
    pos = next((i + 1 for i, r in enumerate(live) if r["id"] == truth), None)
    ex = next((r for r in excl if r["id"] == truth), None)
    c["result"] = {
        "rank": pos, "excluded_by": [f"{h[0]}={h[1]}" for h in ex["hard"]] if ex else [],
        "top5": [{"id": r["id"], "score": r["score"]} for r in live[:5]],
        "truth_score": next((r["score"] for r in live if r["id"] == truth), ex["score"] if ex else None),
        "n_features": len(c["features"]),
    }
    rows.append(c)

in_kb = [c for c in rows if not c["truth_entity_id"].startswith("other:")]
def acc(k): return sum(1 for c in in_kb if c["result"]["rank"] and c["result"]["rank"] <= k)
n = len(in_kb)
excluded = [c for c in in_kb if c["result"]["excluded_by"]]

(ROOT / f"data/validation/cases_{SET}{SUFFIX}.json").write_text(json.dumps(rows, ensure_ascii=False, indent=2), encoding="utf-8")

L = []
L.append(f"# Validasi internal {SET} — laporan kasus open access\n")
L.append(f"Kasus: **{len(rows)}** ({n} dengan diagnosis dalam basis pengetahuan). Bobot KB saat uji: lihat CHANGELOG.\n")
L.append(f"| Metrik | Nilai |\n|---|---|\n| Top-1 | {acc(1)}/{n} ({acc(1)/n*100:.0f}%) |\n| Top-3 | {acc(3)}/{n} ({acc(3)/n*100:.0f}%) |\n| Top-5 | {acc(5)}/{n} ({acc(5)/n*100:.0f}%) |\n| Disingkirkan oleh hard constraint | {len(excluded)}/{n} |\n")
L.append("\n## Hasil per kasus\n")
L.append("| Kasus | Diagnosis histopatologi | Fitur diisi | Peringkat | Skor | Top-3 KB | Sumber |")
L.append("|---|---|---|---|---|---|---|")
for c in rows:
    r = c["result"]; t = c["truth_entity_id"]
    name = EIDS[t]["name_en"] if t in EIDS else t
    rk = f"**{r['rank']}**" if r["rank"] == 1 else (str(r["rank"]) if r["rank"] else f"— (disingkirkan: {', '.join(r['excluded_by'])})")
    top3 = "; ".join(f"{EIDS[x['id']]['name_en'].split(' (')[0]} {x['score']:+d}" for x in r["top5"][:3])
    ref = f"PMC{c.get('pmcid','').replace('PMC','')} · {c.get('license','?')}"
    L.append(f"| {c['case_id']} | {name} ({c.get('patient','')}) | {r['n_features']} | {rk} | {r['truth_score']} | {top3} | {ref} |")
L.append("\n## Kasus dengan peringkat > 1\n")
for c in rows:
    r = c["result"]
    if r["rank"] == 1 or c["truth_entity_id"].startswith("other:"): continue
    L.append(f"### {c['case_id']} — {EIDS[c['truth_entity_id']]['name_en']} (peringkat {r['rank'] or 'disingkirkan'})")
    L.append(f"- Fitur: `{json.dumps(c['features'], ensure_ascii=False)}`")
    if r["excluded_by"]: L.append(f"- Hard constraint yang menyingkirkan: {', '.join(r['excluded_by'])}")
    L.append(f"- Lima teratas: " + ", ".join(f"{x['id']} ({x['score']:+d})" for x in r["top5"]))
    if c.get("notes"): L.append(f"- Catatan pengode: {c['notes']}")
    L.append("")
if problems:
    L.append("\n## Masalah pengodean yang terdeteksi\n")
    L += [f"- {p}" for p in problems]
(ROOT / f"data/validation/results_{SET}{SUFFIX}.md").write_text("\n".join(L) + "\n", encoding="utf-8")
print(f"[{SET}{SUFFIX}] {len(rows)} cases; top-1 {acc(1)}/{n}, top-3 {acc(3)}/{n}, top-5 {acc(5)}/{n}; excluded {len(excluded)}; problems {len(problems)}")
