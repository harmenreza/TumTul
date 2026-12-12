# Protokol Validasi v3 — didaftarkan sebelum pengodean

**Tanggal:** 2026-11-10 · **KB yang diuji:** v0.6.0, dibekukan di `data/validation/kb_snapshot_v0.6.0.json`
(SHA-256 awalan `21313f5c68571196`) · **Skema:** v1.1.0 · **Fitur:** 1.3.0

## Tujuan
Mengonfirmasi pada kasus baru bahwa perubahan v0.6.0 (terutama prior prevalensi) bertahan, dengan komposisi kasus
yang mendekati praktik, bukan satu–dua kasus per entitas.

## Desain
- 52 laporan kasus open access di PMC, terkonfirmasi histopatologi (infeksi: histologi/mikrobiologi), deskripsi radiograf polos.
- **Proporsi mengikuti prevalensi kasar:** 38 kasus (73%) dari entitas berprior 0, 14 kasus (27%) dari entitas
  berprior −1/−2. Alokasi per entitas di §Alokasi.
- Pengodean buta oleh tujuh pengode independen dengan `docs/validation-brief.md` + `docs/validation-brief-v3.md`.
- **Pemilihan kuasi-berturut-turut:** kasus layak pertama dalam urutan terbaru, bukan dipilih menurut tipikalitas.

## Kriteria lulus (ditetapkan sebelum hasil)
| # | Titik akhir | Ambang lulus |
|---|---|---|
| P1 (primer) | Top-3, semua kasus | ≥ 75% |
| S1 | Top-3, kasus tipikal dengan ≥ 8 fitur | ≥ 85% |
| S2 | Top-1, semua kasus | ≥ 50% |
| S3 | Kasus tersingkir oleh hard constraint | ≤ 2 |
| S4 | Efek prior: Top-3 KB v0.6.0 vs v0.6.0 tanpa `base_prior` pada set yang sama | tidak lebih buruk (selisih ≥ 0) |

## Aturan analisis
- **Bobot tidak diubah** setelah hasil diketahui. Temuan dicatat sebagai hipotesis untuk versi berikutnya dan diuji pada set baru.
- Semua kasus yang dikodekan masuk analisis (tidak ada eksklusi pasca-hoc) kecuali kasus yang terbukti melanggar kriteria
  kelayakan (mis. tanpa histopatologi, PMCID duplikat); setiap eksklusi dicatat dengan alasannya.
- Laporan stratifikasi: tipikal/atipikal, ≥8/<8 fitur, prior 0 / −1 / −2.
- v1 dan v2 dijalankan sebagai uji regresi; hasilnya dilaporkan tetapi tidak menentukan lulus/gagal.

## Alokasi
| Grup | Entitas (jumlah kasus) | case_id |
|---|---|---|
| J | giant_cell_tumour_of_bone (4), chondroblastoma (2), clear_cell_chondrosarcoma (1) | V3-01 … V3-07 |
| K | osteosarcoma_conventional (4), ewing_sarcoma (2), osteosarcoma_parosteal (1) | V3-08 … V3-14 |
| L | bone_metastasis (4), plasmacytoma_myeloma (3), chordoma (2) | V3-15 … V3-23 |
| M | chondrosarcoma_central (3), enchondroma (2), osteochondroma (2), periosteal_chondroma (1) | V3-24 … V3-31 |
| N | non_ossifying_fibroma (2), simple_bone_cyst (2), aneurysmal_bone_cyst (2), chondromyxoid_fibroma (1), desmoplastic_fibroma (1) | V3-32 … V3-39 |
| O | fibrous_dysplasia (2), osteoid_osteoma (1), osteoblastoma (1), adamantinoma_ofd_spectrum (1), langerhans_cell_histiocytosis (1), bpop_nora_lesion (1) | V3-40 … V3-46 |
| P | osteomyelitis (2), skeletal_tuberculosis (2), primary_bone_lymphoma (2) | V3-47 … V3-52 |

## Amandemen 1 (2026-11-10, sebelum analisis — 3 dari 7 grup selesai, belum ada skor yang dihitung)
- Kasus di luar cakupan lokasi v1 (tangan/kaki, kraniofasial, iga) **tetap masuk analisis primer**, karena brief
  menyebut lokasi v1 sebagai "diutamakan", bukan syarat kelayakan. Ditambahkan **analisis sensitivitas** terbatas pada
  `bone_class ∈ {long_bone, flat_bone (pelvis), spine_body, spine_posterior, sacrum}`; hasilnya dilaporkan tetapi tidak menentukan lulus/gagal.
- PMCID duplikat antar-grup: kasus kedua (case_id lebih besar) dikeluarkan dan dicatat.
