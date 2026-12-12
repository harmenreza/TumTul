# Brief: pengodean kasus validasi internal v1

Tujuan: membangun set validasi dari laporan kasus **open access** tumor tulang yang memuat
deskripsi radiologis dan diagnosis histopatologis terkonfirmasi, lalu mengodekan fitur
radiologis ke kosakata basis pengetahuan **tanpa melihat bobot** basis pengetahuan.

## Kriteria kasus
- Laporan kasus atau seri kasus kecil dengan **teks lengkap tersedia di PMC** (punya PMCID).
- Memuat deskripsi **radiograf polos** (CT/MRI boleh melengkapi untuk matriks, korteks, massa jaringan lunak).
- Diagnosis akhir **terkonfirmasi histopatologi** (biopsi/reseksi), disebutkan eksplisit.
- Lokasi: tulang panjang, pelvis, spine/sakrum diutamakan (cakupan v1). Tangan/kaki/kalvaria boleh bila entitasnya khas di sana.
- Hindari kasus dengan terapi sebelumnya yang mengubah gambaran (pasca-denosumab, pasca-radiasi, rekurensi).
- Catat lisensi via `get_copyright_status` (CC BY diutamakan; lisensi OA lain boleh — kita hanya mengekstrak fakta).
- Usia pasien harus disebut.

## Kosakata fitur (gunakan KODE persis)
- `age_group`: `0-9` | `10-19_open` | `10-19_closed` | `10-19_unknown` | `20-39` | `40-59` | `60+`
  (10–19: pilih `_open`/`_closed` hanya jika status fisis disebut atau jelas dari usia ≤12 → open; usia 18–19 → closed; selain itu `_unknown`)
- `multiplicity`: `solitary` | `multiple`
- `bone_class`: `long_bone` | `small_tubular_hand_foot` | `flat_bone` (pelvis, skapula, iga, sternum) | `spine_body` | `spine_posterior` | `sacrum` | `clavicle` | `calcaneus` | `patella` | `craniofacial`
- `longitudinal` (tulang panjang saja): `epiphysis_apophysis` | `metaphysis` | `metadiaphysis` | `diaphysis` | `not_applicable`
- `transverse`: `central` | `eccentric` | `cortical` | `juxtacortical_surface`
- `density`: `lytic` | `mixed` | `sclerotic`
- `margin_lodwick`: `IA` (geografik, tepi sklerotik) | `IB` (geografik, tegas, tanpa tepi sklerotik) | `IC` (geografik, tepi tidak tegas/zona transisi lebar) | `II` (moth-eaten) | `III` (permeatif) | `not_applicable` (lesi sklerotik murni/permukaan)
- `cortex`: `intact` | `endosteal_scalloping` | `expansion_shell` | `focal_breach` | `destruction`
- `soft_tissue_mass`: `absent` | `present`
- `periosteal`: `none` | `solid_thin` | `shell` | `lamellated` | `spiculated` | `codman`
- `matrix`: `none` | `osteoid` | `chondroid` | `ground_glass`
- `size_cm` (opsional): `<2` | `2-5` | `>5`
- `clinical_flags` (opsional, array): `night_pain_nsaid_relief` | `known_primary_malignancy` | `fever_or_infection_signs`

Aturan pengodean:
- Kodekan **hanya** fitur yang dinyatakan (eksplisit atau sangat jelas) dalam teks/legenda gambar. Yang tidak disebut: **jangan diisi** (jangan menebak).
- Jika laporan menyebut "well-defined with sclerotic rim" → `IA`; "well-defined/sharply marginated" tanpa menyebut sklerosis → `IB`; "ill-defined", "wide zone of transition" → `IC`; "moth-eaten" → `II`; "permeative" → `III`.
- "No periosteal reaction" → `periosteal: none`. "No soft tissue mass/component" → `soft_tissue_mass: absent`. "Cortex intact / no cortical destruction" → `cortex: intact`.
- Setiap fitur yang diisi **wajib** punya kutipan bukti pendek (≤ 25 kata) dari teks di `evidence`.
- `truth_entity_id` harus salah satu id di bawah. Jika histopatologi menyebut entitas di luar daftar, pakai `other:<nama>` (maksimal 1 kasus seperti ini per agen).

## Daftar id entitas basis pengetahuan
osteosarcoma_conventional, osteosarcoma_parosteal, osteosarcoma_periosteal, osteosarcoma_telangiectatic,
osteoid_osteoma, osteoblastoma, osteochondroma, enchondroma, periosteal_chondroma, chondroblastoma,
chondromyxoid_fibroma, chondrosarcoma_central, clear_cell_chondrosarcoma, giant_cell_tumour_of_bone,
aneurysmal_bone_cyst, non_ossifying_fibroma, simple_bone_cyst, fibrous_dysplasia, adamantinoma_ofd_spectrum,
desmoplastic_fibroma, vertebral_haemangioma, chordoma, plasmacytoma_myeloma, primary_bone_lymphoma,
langerhans_cell_histiocytosis, ewing_sarcoma, bone_metastasis, osteomyelitis, skeletal_tuberculosis,
bone_infarct, paget_disease, brown_tumour, enostosis, stress_fracture, intraosseous_ganglion_geode,
intraosseous_lipoma, bpop_nora_lesion

## Format keluaran (JSON array, satu objek per kasus)
```json
{
  "case_id": "V1-xx",
  "pmid": "", "pmcid": "", "doi": "", "title": "", "journal": "", "year": 2020,
  "license": "CC BY 4.0", "license_status": "verified|unverified",
  "patient": "M, 17 th",
  "truth_entity_id": "giant_cell_tumour_of_bone",
  "histopathology_quote": "kutipan ≤ 30 kata yang mengonfirmasi diagnosis",
  "typicality": "typical|atypical",
  "features": { "age_group": "10-19_closed", "bone_class": "long_bone", "...": "..." },
  "evidence": { "age_group": "a 17-year-old boy ... physes were closed", "bone_class": "distal femur", "...": "..." },
  "notes": "catatan singkat bila ada"
}
```

Alat: gunakan server PubMed (`mcp__PubMed__search_articles`, `mcp__PubMed__get_article_metadata`,
`mcp__PubMed__get_full_text_article` dengan PMCID, `mcp__PubMed__get_copyright_status`). Bila alat
belum termuat, muat dengan ToolSearch `select:mcp__PubMed__search_articles,mcp__PubMed__get_article_metadata,mcp__PubMed__get_full_text_article,mcp__PubMed__get_copyright_status,mcp__PubMed__convert_article_ids`.
Contoh kueri: `"giant cell tumor" AND bone AND "case report" AND radiograph AND (histopathology OR biopsy) AND free full text[sb]`.
Simpan hasil ke berkas yang ditentukan dalam penugasan, JSON valid (array), UTF-8.
