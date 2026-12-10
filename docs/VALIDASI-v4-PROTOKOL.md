# Protokol Validasi v4 — kasus ilustratif dari review article (didaftarkan sebelum pengodean)

**Tanggal:** 2026-11-10 · **KB yang diuji:** v0.6.0, snapshot yang sama dengan v3 (`data/validation/kb_snapshot_v0.6.0.json`,
SHA-256 awalan `21313f5c68571196`) · **Skema:** v1.1.0 · **Fitur:** 1.3.0

## Tujuan
Mengukur kinerja pada **presentasi klasik** — kasus yang dipilih penulis review untuk mengilustrasikan sebuah entitas —
sebagai pelengkap v3 yang didominasi kasus atipikal. Bersama v3, hasil ini membatasi rentang kinerja dari dua sisi.
Ini **bukan** ukuran akurasi pada praktik.

## Desain
- 74 kasus ilustratif (2 per entitas × 37 entitas, dari dua review berbeda), review article OA di PMC; brief `docs/validation-brief-v4.md`.
- Semua artikel di registri sumber KB dan semua PMCID v1–v3 dikecualikan (mencegah sirkularitas dan duplikasi).
- Kodekan hanya deskripsi pasien ilustratif, bukan deskripsi umum entitas. Pengodean buta oleh sembilan pengode.
- Pemilihan kuasi-berturut-turut (review terbaru, kasus layak pertama).

## Kriteria lulus (ditetapkan sebelum hasil)
| # | Titik akhir | Ambang |
|---|---|---|
| P1 (primer) | Top-3, semua kasus | ≥ 80% |
| S1 | Top-1, semua kasus | ≥ 55% |
| S2 | Kasus tersingkir hard constraint | ≤ 2 |
| S3 | Efek prior (Top-3 dengan vs tanpa `base_prior`) | selisih ≥ 0 |
| S4 | Top-3 subset `histology_stated` | dilaporkan (deskriptif) |

## Aturan analisis
- Bobot tidak diubah setelah hasil. Tidak ada eksklusi pasca-hoc kecuali pelanggaran kelayakan yang terdokumentasi
  (mis. sumber ternyata laporan kasus atau ada di registri). PMCID+figur duplikat: kasus kedua dikeluarkan.
- Peringkat utama sama dengan v1–v3 (posisi dalam daftar terurut); peringkat sadar-seri dilaporkan deskriptif.
- Stratifikasi: konfirmasi (histology_stated / not_stated), ≥8 / <8 fitur, prior 0 / −1 / −2.

## Alokasi (sama dengan v2)
| Grup | Entitas (2 kasus masing-masing) | case_id |
|---|---|---|
| A | osteosarcoma_conventional, osteosarcoma_telangiectatic, ewing_sarcoma, primary_bone_lymphoma | V4-01 … V4-08 |
| B | osteosarcoma_parosteal, osteosarcoma_periosteal, periosteal_chondroma, bpop_nora_lesion | V4-09 … V4-16 |
| C | giant_cell_tumour_of_bone, aneurysmal_bone_cyst, chondroblastoma, clear_cell_chondrosarcoma | V4-17 … V4-24 |
| D | chondromyxoid_fibroma, non_ossifying_fibroma, simple_bone_cyst, desmoplastic_fibroma | V4-25 … V4-32 |
| E | enchondroma, chondrosarcoma_central, osteochondroma, intraosseous_lipoma | V4-33 … V4-40 |
| F | osteoid_osteoma, osteoblastoma, fibrous_dysplasia, adamantinoma_ofd_spectrum | V4-41 … V4-48 |
| G | langerhans_cell_histiocytosis, vertebral_haemangioma, chordoma, plasmacytoma_myeloma | V4-49 … V4-56 |
| H | bone_metastasis, osteomyelitis, skeletal_tuberculosis, brown_tumour | V4-57 … V4-64 |
| I | bone_infarct, paget_disease, enostosis, stress_fracture, intraosseous_ganglion_geode | V4-65 … V4-74 |
