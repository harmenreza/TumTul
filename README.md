# TumTul — Tumor Tulang

*Referensi diagnosis banding lesi tulang* · bone lesion differential reference app
(named TumTul on 2026-11-10; earlier working titles: BoneDx, Bone Tumour Differential)

An Android reference/educational app that returns a **ranked, reasoned differential**
for bone tumours from user-selected imaging features (age, bone, location within bone,
lytic/sclerotic, margin, periosteal reaction, matrix, etc.), with a source citation
for every statement.

**Owner:** MSK oncology radiologist, Indonesia · **Language of content:** Bahasa Indonesia
with standard English (WHO) entity names · **Status:** v0.6.7 — data schema v1.2.0,
37 entities (v1 scope: long bones + pelvis + spine), web prototype published with the
"Negatoskop" theme and light/dark mode; four internal validation sets run (no accuracy claim);
practice-case validation pending. **Knowledge base: KB 0.6.4 (2026-11-22)** — weights, priors and rules unchanged
since 0.6.0; 41 sources (31 verified, 10 cite-only); `tools/validate_kb.py` prints OK against schema v1.2.0.
Start a new session from `docs/HANDOFF-SKORING.md` (scoring and sources) or `docs/HANDOFF-UI.md` (interface).

## What this app is and is not

- It **is** a reference and teaching tool for radiologists and trainees.
- It **is not** a diagnostic device. It never outputs a single diagnosis; it always shows
  a ranked list, the reasoning per feature, and the sources.
- It **never** analyses images and **never** stores patient data. All inputs are feature
  selections made by the user from their own reading.
- Two output axes are kept separate: (A) radiographic aggressiveness, (B) compatible
  entities ranked by score. Aggressive-looking ≠ malignant.

## Content rules

- Facts come from open sources only: CC BY journal articles, WHO 5th-edition
  classification criteria restated in our own words, Radiopaedia with full
  CC BY-NC-SA attribution. Closed-access landmark papers may be cited bibliographically
  (`license_status: cite_only`) but nothing from them is reproduced.
- Every entity and every weight in the knowledge base carries one or more source codes
  (`S-xx`) that resolve to `data/sources.json`.
- Licence status of each source is tracked (`verified` / `to_verify` / `cite_only`).
  Nothing marked `to_verify` is reused beyond restated facts until confirmed.
- Non-commercial-licensed sources (CC BY-NC, CC BY-NC-SA) constrain distribution:
  the app must stay free and ad-free, or those sources must be replaced.

## Visual design (since v0.6.7)

Theme **"Negatoskop"**: warm film-viewer light mode and a PACS reading-room dark mode, switchable
in the header (Sistem / Terang / Gelap; stored per device only).

| Token | Light | Dark | Role |
|---|---|---|---|
| `--bg` | #F3EFE6 | #0E1215 | page |
| `--surface` | #FBF9F4 | #161B1F | panels, tiles |
| `--fg` / `--muted` | #1C2024 / #5A5F66 | #E7E3DA / #9AA0A6 | text |
| `--accent` (rust) | #A3471F | #E8935F | what the app computes: active tab, score bar, nav |
| `--sel`, `--link` (teal) | #2E5C63 | #7FB6BC | what the user entered and what is cited |
| `--warn` / `--crit` | #8A5A12 / #8E2F22 | #D9A653 / #E8806A | Axis A scale, notices |

Rules: no red/green on the ranked list (behaviour is written as a neutral word; the label carries the meaning);
all text pairs ≥ 4.5:1. Fonts: Source Serif 4 (headings, the sentence form), IBM Plex Sans (UI),
IBM Plex Mono (version labels, film tags), and on the film surfaces Barlow Semi Condensed (film sheet, live list) and
Courier Prime (typed findings strip) — all SIL OFL 1.1; bundled in the Flutter app (see `LICENSES.md` §5).
The same tokens are to be mapped to a Flutter `ThemeData` light/dark pair.

Film surfaces (since 2026-12-23) keep one fixed palette in both themes, because a radiograph is dark either way:

| Token | Value | Role |
|---|---|---|
| `--film` / `--film-2` | #0A141C / #14222D | film base: schematic film, live list, film sheet |
| `--film-ink` / `--film-soft` / `--film-muted` | #F1F5F7 / #DCE4E9 / #A9B7C1 | text on film |
| `--film-line` / `--film-edge` | #2A3A46 / #5B6B77 | rules, empty wedge steps |
| `--wax` | #F4C531 | wax-pencil marks the app makes: active part of the drawing, Sumbu A tick, movement in the ranking, links on film; never a filled button |
| `--paper` / `--paper-ink` | #E9EFF3 / #10202B | the typed findings strip |
| `--lightbox` | #DFE7EC (light) / #25333E (dark) | frame around a film |

**Combined UI (since 2026-12-23, owner's choice of 2026-12-23).** The assessment has two steps, *Fitur* and *Banding*:

- *Fitur* — input from the 5 December mockup (`design/mockup_input.html`): one schematic film that redraws from the
  entries, an editor for one feature at a time (a row of feature buttons, then value chips with the pictograms), and the
  report sentence with one blank per feature. A tap on the bone places the lesion (fills long bone, longitudinal and
  transverse position at once); a tap on the lesion, the cortex beside it or the outside of the cortex opens that part
  in the editor; a tap on a blank opens that feature. The whole-bone drawing exists for long bones only; any other bone
  gets a plain section (cortex and medulla) on which everything else draws the same way. On a phone the film stays in
  view while the editor scrolls. The drawing is a schema of the reader's own entries, never a patient image.
- *Live differential* (concept B1) — under the form, a film strip "Banding saat ini" that is recomputed after every
  entry: the last entry, which entities it excluded or brought back, what happened at rank 1, and the top rows with
  "naik n / turun n / baru masuk / kembali" against the ranking before that entry. Its head sticks above the bottom
  nav while the list is below the fold. From 1024 px the same line and marks sit on the film sheet instead.
- *Banding* — the result as one film sheet (concept A2): identity block (KB version, "bukan data pasien"), the typed
  findings strip with Salin, Sumbu A as a 0–9 scale with a wax-pencil tick, and Sumbu B as ranked rows with a step
  wedge (one step = 3 points; a larger step only when the top score exceeds 24, stated in the section head), tied
  entities held by one bracket, reasons with weights and sources under each row.

All of it is display: `score()`, `rank()`, `axisA()`, the dependency and conflict rules, the case code, practice mode
and the comparison sheet are unchanged, and nothing reads an image. The ranked list now shows the first 7 rows (plus
ties with the 7th, up to 10) instead of 5, to match the live list. Code in `web/template.html`: `drawFilm()`, `geo()`,
`paintInput()`, `goFeat()` (input); `track()`, `moveOf()`, `paintLive()` (live differential); `update()`, `topOf()`,
`paintEksp()` (film sheet). Concept B2 ("bagaimana jika") is not built yet.

Original visual elements (since 2026-11-19): the options for margin, periosteal reaction and matrix carry
schematic pictograms drawn for this project (radiograph convention: light = dense, dark = lucent), defined in
`web/template.html` (`PICTO`); to be redrawn as Flutter `CustomPainter`/SVG assets from the same paths. The location
sheet of that date (longitudinal section + cross-section) was replaced on 2026-12-23 by the schematic film.

Findings summary (since 2026-11-19; a typed strip on the film sheet since 2026-12-23): "Deskripsi temuan"
assembles the filled features into one expertise-style description sentence, with a copy button. It only restates the
user's entries (unfilled features are not mentioned), never names an entity or a behaviour, and reads no weights or
scores. Phrase dictionary and assembler live in `web/template.html` (`EK*`, `ekspertise()`, `paintEksp()`) as display
text outside the data schema; port them to Dart unchanged.

Layout (since 2026-12-05; two steps since 2026-12-23): phone-first with the Fitur / Banding tabs; at 1024 px and wider
the tabs give way to two columns (input left, film sheet right) so results update beside the input.

Case code (since 2026-12-05): "Bagikan" shows a short code of the current feature choices (`TT1-` + one character per
feature in `data/features.json` order, `-` for an empty feature) that another reader pastes to open the same entries; when the page is served
the code is also kept in the address as a plain hash (`#TT1-…`), so on claude.ai the Share menu's Copy link
opens the same entries; opened directly over http(s), "Salin tautan" copies that address. It holds feature choices
only, never patient data. Any change to the order or number of features or values in `data/features.json` breaks old
codes: bump the prefix (`TT2-`) when that happens.

Term language (since 2026-12-05): an **ID / EN** switch in the header shows feature and value labels from
`label_en` instead of `label_id` everywhere they appear (editor title and chips, Sumbu A, reasons, excluded
lists, comparison, practice answer, notices). Help texts, definitions, pitfalls, weight notes, captions, the findings
sentence and the UI wording stay Indonesian: they exist only in Indonesian and translating them would be new KB
content. Stored per device like the theme (`tumtul-terms`). Code: `lab()`, `applyTerms()` in `web/template.html`.

Practice mode (since 2026-12-05): "Latihan" in the bottom nav shows one approved example image (`data/images.json`)
with its entity, caption and file title hidden (author, repository and licence stay visible under the image). The
reader fills in the features as usual and opens the answer: entity, caption, full attribution, and where the reader's
own entries rank that entity (or which entry excludes it), with the entries that lowered its score and a shortcut to
compare it with the top-ranked entity. Images are drawn without repeats until all 79 have been shown. The images have
no coded reference reading, so the reading is not graded; the session tally (opened / rank 1 / top 3 / excluded) lives
only in the page and is not an accuracy measure. Owner decisions (2026-12-05): file title and source link stay
hidden until the answer; no per-feature grading; no extra image button inside the picker. Entries made before practice are restored on exit. Code: `prac*`
functions and `openViewer()` in `web/template.html`.

Entity comparison (since 2026-12-05): "Bandingkan entitas" on Sumbu B (and a button inside each ranked entity) opens a
sheet with two or three chosen entities side by side: their weights for the reader's entries with the score per
column, then the values of the features not yet entered whose weights differ by 2 or more ("show all" lists every
value), the special rules that did not fire, and each entity's pitfalls. Excluded entities can be chosen, so it also
answers "why not X?". It reads `feature_weights` exactly as `score()` does and changes nothing; with no entries it
works as a teaching view. Code: `compareHTML()`, `openCompare()` in `web/template.html`.

## Repository layout

```
README.md                     this file
KB_VERSION                    the knowledge-base version (one line); build_web.py and build_matrix.py read it — bump with every KB release
LICENSES.md                   licences of code, content, fonts and each source class
CHANGELOG.md                  running log of changes
docs/SKEMA-DIAGNOSIS.md       the diagnostic scheme (features, tables, scoring logic, decisions) — ID
schema/kb-schema.json         JSON Schema for the knowledge base — v1.2.0 (1.1.0: base_prior, 2026-11-10; 1.2.0: three licence values, 2026-11-22; both owner-approved)
schema/kb-schema.draft.json   superseded draft, kept for history
data/features.json            input feature enumerations (ID/EN labels, help text)
data/sources.json             source registry with licence status
data/entities/<id>.json       one file per entity: weights, rules, pitfalls, sources (37)
data/validation/             blind-coded validation cases, results, raw coder output
docs/validation-brief.md      coding brief for validation cases
docs/VALIDASI-INTERNAL-v1.md  validation report v1
tools/build_entities_batch1.py  generator, batch 1 (19 entities) — single source of truth for weights
tools/build_entities_batch2.py  generator, batch 2 (18 entities); imports batch 1 helpers
tools/validate_kb.py          schema + cross-reference validation (run before every commit)
tools/score_smoke.py          reference scoring implementation + 18 classic-vignette smoke tests
tools/kbversion.py            reads KB_VERSION and the schema version (from the title of schema/kb-schema.json) for the built pages
tools/build_web.py            inlines features + entities + sources into web/template.html → web/index.html
tools/build_form.py           builds the practice-case reading form web/form.html from web/form_template.html
docs/FORMULIR-KASUS-PRAKTIK.md  practice-case form: roles, access rules, privacy, data dictionary, export
docs/PROPOSAL-VALIDASI-PRAKTIK.md  research proposal for the practice-case validation: summary, open decisions, link to the full manuscript
tools/sample_size_p1.py       sample-size and power calculations for the practice-case validation (exact binomial; reader-study simulation)
web/template.html             prototype UI (Indonesian), scoring JS mirrors score_smoke.py; theme tokens in :root
data/images.json              example-image registry for the Sumbu B gallery (separate from the KB schema); only status "approved" is shown
web/img/                      example radiographs (JPEG, 500–1600 px); files kept in GitHub harmenreza/TumTul
tools/fetch_commons.py, tools/fetch_pmc.py   candidate fetchers (run as GitHub Actions; Commons + PMC open access)
                              image-search outputs (candidates/, candidates_pmc/, hires/, pool_sizes/, ±170 MB) live only on
                              branch arsip/gambar-kandidat since 2026-12-13; run the fetch workflows from that branch, never main
tools/fetch_hires.py          fetches full-resolution originals of the picked images (GitHub Action)
tools/assemble_images.py      picks + Indonesian captions -> web/img/ + data/images.json (crop, resize, attribution)
tools/refresh_images.py       applies an image-review file (tools/image_review_*.json): higher-resolution versions, new candidates
tools/image_picks.json, tools/image_captions_id.json   selected images per entity and our own captions
web/index.html                built, self-contained prototype (published as a Claude artifact)
design/mockup_input_template.html, design/mockup_input.html   design mockup of a redrawn input screen (2026-12-05): schematic radiograph + report sentence as the form; built into the prototype on 2026-12-23, kept as the design record
tools/build_mockup.py         builds the mockup (inlines feature labels and the report phrase dictionaries; reads only)
tools/build_matrix.py         builds the scoring-matrix reference page web/matrix.html from web/matrix_template.html (reads the KB, changes nothing)
web/matrix_template.html      scoring-matrix page (English labels, Negatoskop tokens); published as the artifact "TumTul scoring matrix"
docs/HANDOFF-UI.md            session handoff: UI work (2026-11-19)
docs/HANDOFF-SKORING.md       session handoff, state at KB 0.6.4 (2026-11-22): where everything is, open decisions, how to work — ID
docs/TINJAUAN-SKOR-v0.6.md    scoring review of KB 0.6.0: findings and 34 hypotheses for v0.7 (review only, nothing applied) — ID
docs/tinjauan-skor-v0.6-hard-constraints.csv   all 322 hard constraints classed a/b/c by the review
tools/apply_source_overrides.py  owner-approved source changes (KB 0.6.1–0.6.4) applied after the generators; proves only source_ids change
docs/USULAN-SUMBER-v0.7.md    source work log: every candidate read, verdict per claim, what was registered (KB 0.6.1–0.6.4) and what was not, hypothesis candidates — ID
docs/tinjauan-*-keluaran.txt  full printed output of the two review scripts (repository; project copy since 2026-12-10)
web/matrix.html               built scoring-matrix page, KB 0.6.4 (repository; project copy since 2026-12-10; published as an artifact)
tools/review_scoring.py       read-only analysis behind the review; prints every figure in the report
tools/review_cases_v1_v4.txt  compact transcription of the 193 coded validation cases, used by review_scoring.py
docs/TINJAUAN-SUMBER-v0.6.md  full-text source check of KB 0.6.0: does the cited source support the claim? (review only) — ID
docs/tinjauan-sumber-v0.6.csv verdict per checked claim (312 claims in sets A–D, plus the 5 rules)
tools/review_sources.py       combines the evidence file into verdicts and prints every figure in the source check
tools/review_source_evidence.tsv   hand-recorded finding per claim per source (526 rows: locator + note in own words)
tools/review_source_coverage.tsv   which source covers which entity (radiographic description / age-location / mention / nothing)
flutter/                      Android app (after the web prototype is validated)
```

## Build

```
python3 tools/build_entities_batch2.py   # regenerates batch 1 and 2
python3 tools/apply_source_overrides.py  # re-applies owner-approved source changes (source_ids only; KB 0.6.1–0.6.4); --check to verify
python3 tools/validate_kb.py             # must print OK
python3 tools/score_smoke.py             # prints 20/20: 19 outright, plus the deliberate osteomyelitis/Ewing tie, which counts as first
python3 tools/build_web.py               # writes web/index.html (inlines KB + data/images.json; checks approved images exist)
python3 tools/build_matrix.py            # writes web/matrix.html; for KB 0.6.0 prints 37 entities, 62 values, 1584 claims, 322 hard, 5 rules
```

## Scoring logic (reference)

`tools/score_smoke.py` is the normative implementation: per entity,
`score = base_prior + Σ feature weights (given inputs) + Σ matching rule weights`; any weight of −5 is a
hard constraint that moves the entity to an "excluded because…" list instead of deleting
it. `unknown` inputs contribute nothing. The web and Flutter implementations must
reproduce its output on the vignettes in that file.

### Scoring reference views (since 2026-11-21)

Two read-only views of the scoring, for teaching and for reviewing weights. Neither changes the KB or the app.

- **Scoring matrix** — https://claude.ai/artifact/Do4A9wGh2uZFZzU9UxN8yv. All 37 entities (rows) against the 62
  feature values offered in the app (columns), each weight colour-coded +3 … −5, with the prevalence prior, the 5
  special rules and the Axis A point table. Tap a cell for its note and source codes. Built by
  `tools/build_matrix.py`; rebuild and republish to the same artifact whenever weights, entities or feature values
  change, and check the printed counts against the KB.
- **Scoring flow** (Whiteboard) — https://claude.ai/artifact/DajnwWgBN7vsYrBBA2SKqF. Reader's features → UI input
  rules → Axis A (0–9 points, three classes) and Axis B (prior + weights + rules → −5 check → excluded list or
  ranked compatible list) → screen. Drawn by hand, not generated: update it when the scoring logic or the
  ranking display changes.

KB 0.6.0 in numbers: 1584 weighted claims (192 at +3, 248 at +2, 382 at +1, 179 explicit 0, 257 at −2,
322 at −5; plus 4 `not_applicable` claims at 0 that the app hides), 16 entities with a non-zero prior, 5 rules.

## Stack

1. Knowledge base as JSON (validated against `schema/kb-schema.draft.json`).
2. Scoring logic first as a static web prototype (plain HTML/JS, no backend, no tracking).
3. Flutter for Android, reading the same JSON.

## Governance

- **Data schema changes require explicit approval from the owner before they are made.**
  Propose changes as a diff against `schema/kb-schema.draft.json` and wait.
- `README.md`, `LICENSES.md` and `CHANGELOG.md` are kept current with every change.
- Indonesian IP registration (HAKI) is planned; keep authorship/attribution records clean.

## Roadmap (short)

- [x] Literature sweep (PubMed, OpenAlex) and source registry with licence check
- [x] Diagnostic scheme v0.1 (`docs/SKEMA-DIAGNOSIS.md`)
- [x] Design decisions (§6) → `schema/kb-schema.json` v1.0.0 frozen
- [x] Batch 1: 19 core entities + validator + smoke tests
- [x] Batch 2: 18 further v1 entities (37 total)
- [x] Web prototype: form → aggressiveness axis + ranked reasoned differential + sources tab
- [x] Confirm licences in `data/sources.json` (24 verified, 6 cite-only at the time; 31 and 10 at KB 0.6.4)
- [x] Internal validation v1 on 31 open-access case reports (`docs/VALIDASI-INTERNAL-v1.md`):
      Top-3 84%, Top-5 87% after post-hoc corrections
- [x] Three feature values added after v1 (continuity, saucerization, periosteal present-unspecified)
- [x] Confirmation set v2 (74 new case reports, weights untouched): Top-3 68% overall,
      89% on typical cases with ≥8 features (`docs/VALIDASI-INTERNAL-v2.md`)
- [x] v0.6.0: prevalence prior (schema v1.1.0), haemangioma trabecular value, relaxed hard
      constraints, osteomyelitis/TB/GCTB weights, UI dependency rules
- [x] Pre-registered confirmation set v3 (52 cases): primary criterion NOT met (Top-3 48% vs ≥75%);
      open-access case reports judged exhausted as a validation instrument (`docs/VALIDASI-INTERNAL-v3.md`)
- [x] Pre-registered set v4 from review-article illustrative cases (36 analysed): primary criterion NOT met
      (Top-3 69% vs ≥80%; Top-5 83%); typical but sparse input (mean 4.5 features) — `docs/VALIDASI-INTERNAL-v4.md`
- [x] v0.6.3 UI: ties shown explicitly; sparse-input warning (< 6 features); impossible value pairs blocked
- [x] v0.6.7 UI: "Negatoskop" colour theme, serif/sans/mono type system, light/dark/system switch
- [x] Scoring reference views: flow diagram (Whiteboard) and full entity × feature-value matrix (2026-11-21)
- [x] Combined UI direction chosen by the owner and built into the prototype (2026-12-23): schematic-film input,
      live differential, result as a film sheet; "bagaimana jika" (B2) to follow
- [ ] Share prototype with colleagues as an educational tool, without accuracy claims; collect feedback
- [x] Practice-case reading form (digital, same codes as the app, reader blinding, export) — `docs/FORMULIR-KASUS-PRAKTIK.md`
- [x] Research proposal for the practice-case validation drafted (two stages: diagnostic accuracy on 200 cases,
      reader study 12 readers × 80 cases) — `docs/PROPOSAL-VALIDASI-PRAKTIK.md`; owner decisions pending
- [ ] Practice-case validation: consecutive biopsy-proven cases, features read from images, pre-registered
      protocol, ethics approval (v1–v3 remain regression tests: `validate_cases.py v1|v2|v3`)
- [x] Scoring review of KB 0.6.0 (`docs/TINJAUAN-SKOR-v0.6.md`, 2026-11-21): 34 hypotheses and 7 schema options; nothing applied
- [x] Full-text source check (`docs/TINJAUAN-SUMBER-v0.6.md`, 2026-11-22): in the unbiased sample 9 of 40 claims are
      supported by their cited source, 20 not found; three entities have no radiographic source; nothing applied
- [x] KB 0.6.1 (2026-11-22, sources only, scores identical to 0.6.0): CMF claims re-cited from S-06 to S-18;
      S-31 and S-32 (two CC BY spine reviews) registered and cited for chordoma and vertebral haemangioma (32 sources);
      prototype republished
- [x] KB 0.6.2 (2026-11-22, sources only, scores identical to 0.6.0): S-33 (periosteal osteosarcoma) and S-34, S-35
      (desmoplastic fibroma) registered and cited on supported claims only (35 sources); prototype republished
- [x] KB 0.6.3 (2026-11-22, sources only, scores identical to 0.6.0): S-36 (spinal tuberculosis imaging review,
      cite-only) registered and cited on 8 skeletal-tuberculosis claims (36 sources); prototype republished
- [x] KB 0.6.4 (2026-11-22, sources only, scores identical to 0.6.0): S-37 to S-39 (skeletal tuberculosis) and S-40,
      S-41 (desmoplastic fibroma) registered and cited on supported claims only (41 sources); prototype republished
- [x] Schema v1.2.0 (2026-11-22, owner-approved): `CC BY 3.0`, `CC BY 2.0`, `CC BY-NC 3.0` added to the licence enum;
      `validate_kb.py` prints OK
- [x] Schema, `validate_kb.py` and `score_smoke.py` added to the GitHub repository (2026-11-22)
- [x] The two generators (`build_entities_batch1.py`, `build_entities_batch2.py`), the validation data and the other
      project-only files proposed for the GitHub repository as exact copies (2026-12-10, pull request); the generators
      reproduce all 37 entity files exactly
- [ ] Sources still missing: periosteal reaction in desmoplastic fibroma; matrix weights for skeletal tuberculosis;
      age and margins for vertebral haemangioma; the S-01-only entities (H-26)
- [ ] Owner to assess the review's hypotheses (which to keep, drop or reword) before any is taken into v0.7
- [ ] Prepare v0.7 hypotheses (CMF/GCTB weights, explicit ties, sparse-input warning) for evaluation on practice cases
- [ ] Batch 3 (v2): hands/feet, calvaria, clavicle entities; dedifferentiated and
      mesenchymal chondrosarcoma; CRMO; leukaemia; Erdheim-Chester
- [ ] Flutter app reading the same JSON (theme tokens and bundled OFL fonts per `LICENSES.md` §5)

## Example images (Sumbu B gallery)

Button "Lihat contoh gambar" on each ranked entity opens up to three typical radiographs with our own caption
and full attribution. Selection rules (owner): pre-treatment radiographs only; most typical case only (no source
that calls the case atypical, unusual, rare-site, aggressive, mimic or misdiagnosed); longest side ≥ 500 px after
cropping; licence CC0 / public domain / CC BY / CC BY-SA only. Every image is approved by the owner before it is
shown. Status 2026-12-23: 79 approved images, at least one for each of the 37 entities.
Two exceptions, each approved by the owner on 2026-12-23 because no better open image was found: vertebral
haemangioma is shown on CT (corduroy and polka-dot signs); clear cell chondrosarcoma is shown as a radiograph with a CT
panel, from a source that reports two synchronous lesions (the humeral lesion shown has the classic appearance).

Quality review 2026-12-23: the 66 images approved until then were looked at again. 14 were replaced by the same figure at higher
resolution (taken from the article PDF), 6 lost a white frame, 23 new images were added and 12 weak ones retired
(status `rejected`, not shown); the owner approved this on 2026-12-23. The list is `tools/image_review_2026_12.json`;
`tools/refresh_images.py <that file> --approve` rebuilds the files and the registry. The CT image for vertebral
haemangioma comes from `tools/image_review_2026_12b.json`. The image for clear cell chondrosarcoma comes from
`tools/image_review_2026_12c.json`.

The approved images (`web/img/`) and their registry (`data/images.json`) stay on `main` and are all the build needs.
The image-search working folders (`candidates/`, `candidates_pmc/`, `hires/`, `pool_sizes/`) were moved off `main`
on 2026-12-13 and are kept unchanged on branch `arsip/gambar-kandidat`. For a new image search: run the fetch workflows
(Actions → Run workflow → branch `arsip/gambar-kandidat`; they refuse to run on `main`), then run
`tools/assemble_images.py <checkout of arsip/gambar-kandidat> <repo root> …` from `main` so only `web/img/` and
`data/images.json` change there. Merge `main` into the archive branch first if the fetch tools have changed.
