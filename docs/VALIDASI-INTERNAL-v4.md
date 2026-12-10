# Validasi Internal v4 — Kasus Ilustratif dari Review Article (KB v0.6.0)

**Tanggal:** 2026-11-10 · **Protokol:** `docs/VALIDASI-v4-PROTOKOL.md` (didaftarkan sebelum pengodean) ·
**KB:** snapshot v0.6.0 yang sama dengan v3 · **Data:** `data/validation/cases_v4.json`, `results_v4.md`,
`results_v4_noprior.md`, eksklusi `data/validation/v4_exclusions.json`

## 1. Ringkasan

Tujuan v4 adalah menghilangkan bias atipikal laporan kasus. Itu tercapai: 33 dari 36 kasus tipikal. Tetapi muncul bias
lain: legenda figur review hanya mendeskripsikan fitur yang menonjol, sehingga rata-rata **hanya 4,5 fitur** yang dapat
dikodekan (v3: 6,0). **Kriteria primer tidak terpenuhi** (Top-3 69%, ambang ≥ 80%). Pada kasus tipikal
yang sangat ringkas ini, diagnosis tetap berada di lima besar pada 83% kasus (92% bila skor seri dihitung setara).

## 2. Pelaksanaan dan kepatuhan protokol

- **Terisi 38 dari 74 slot** (51%), mencakup 27 dari 37 entitas. Penyebab utama kekosongan adalah akses: alat teks lengkap
  PubMed membuang legenda figur untuk sebagian besar penerbit (MDPI, Springer, Elsevier, Thieme, BJR), sementara halaman
  PMC/Europe PMC terblokir. Pengode membaca legenda dari halaman penerbit bila tersedia lewat pencarian web.
- **Konsekuensi untuk aturan pemilihan:** urutan "terbaru dulu" berlaku di antara review yang **dapat dibaca**, bukan seluruh
  PubMed. Pada grup A, B, dan E sebagian kutipan bukti disusun ulang dari potongan teks halaman penerbit dan belum
  diverifikasi kata per kata terhadap PDF.
- **Eksklusi kelayakan (terdokumentasi, sesuai protokol):** V4-51 (hemangioma vertebra) dan V4-53 (kordoma) tidak memiliki
  deskripsi radiograf (CT/MRI saja), sedangkan brief mensyaratkan radiograf. **Dianalisis: 36 kasus.**
- Deviasi pemilihan yang dicatat tetapi tidak menyebabkan eksklusi: V4-73 ditemukan lewat pencarian web, bukan kueri protokol.
- Tidak ada duplikat PMCID+figur; tidak ada artikel dari registri sumber KB.
- Entitas tanpa kasus: CMF, desmoplastic fibroma, kondroblastoma, clear cell CS, BPOP, infark tulang, Paget, enostosis,
  fibrous dysplasia, mieloma/plasmasitoma (dan hemangioma vertebra, kordoma setelah eksklusi).

## 3. Hasil terhadap kriteria

| # | Titik akhir | Ambang | Hasil | Status |
|---|---|---|---|---|
| P1 | Top-3, semua kasus (n=36) | ≥ 80% | **69%** (25/36) | **Gagal** |
| S1 | Top-1, semua kasus | ≥ 55% | 47% (17/36) | Gagal |
| S2 | Tersingkir hard constraint | ≤ 2 | 0 | Lulus |
| S3 | Efek prior (Top-3 dengan vs tanpa `base_prior`) | ≥ 0 | 25 vs 24 (+1) | Lulus |
| S4 | Top-3 subset `histology_stated` (n=5) | deskriptif | 80% | — |

Top-5: 83% (30/36). Peringkat sadar-seri (deskriptif): Top-1 56%, Top-3 81%, Top-5 92%.

## 4. Stratifikasi (deskriptif)

| Subset | n | Top-1 | Top-3 | Top-5 |
|---|---|---|---|---|
| Semua | 36 | 47% | 69% | 83% |
| ≥ 6 fitur | 9 | 33% | 78% | 89% |
| < 6 fitur | 27 | 52% | 67% | 81% |
| Prior 0 | 24 | 58% | 71% | 88% |
| Prior −1 | 7 | 14% | 71% | 71% |
| Prior −2 | 5 | 40% | 60% | 80% |

Kegagalan terbesar terjadi pada kasus dengan 2–3 fitur. Contohnya limfoma tulang V4-07, yang radiografnya hanya disebut
"texture change" (peringkat 31), stres fraktur dengan radiograf normal (V4-71, V4-72), dan TB, kista simpel, serta
osteomielitis dengan 3 fitur. Dengan input sesedikit itu, peringkat praktis hanya ditentukan oleh usia dan lokasi.

## 5. Perbandingan v3 dan v4 (KB yang sama)

| Set | Sumber | % tipikal | Fitur rata-rata | Top-1 | Top-3 | Top-5 | Top-3 sadar-seri |
|---|---|---|---|---|---|---|---|
| v3 (n=52) | laporan kasus, kuasi-berturut | 37% | 6,0 | 21% | 48% | 58% | 56% |
| v4 (n=36) | ilustrasi review | 92% | 4,5 | 47% | 69% | 83% | 81% |

1. **Tipikalitas penting.** Meski v4 punya lebih sedikit fitur, Top-3 naik 21 poin dan Top-5 25 poin. Bias atipikal
   laporan kasus memang menekan hasil v3, sesuai dugaan pemilik.
2. **Kekayaan input adalah batas berikutnya.** Kedua set gagal pada kriteria primer karena literatur, baik laporan kasus
   maupun legenda review, hanya memberi 4–6 fitur. Alat ini dirancang untuk radiolog yang membaca gambar langsung dan dapat
   mengisi 10 atau lebih fitur. Kondisi itu belum pernah benar-benar diuji.
3. **Skor seri** kembali menjelaskan sebagian besar selisih Top-3 (69% → 81% sadar-seri). Pemecah seri menurut abjad merugikan.

## 6. Kesimpulan

- Tidak ada perubahan bobot (sesuai protokol). Temuan v4 menguatkan dua usulan UI dari v3: **tampilkan seri secara eksplisit**
  dan **peringatan bila input < 6 fitur**. Keduanya bukan perubahan bobot dan dapat diterapkan tanpa melanggar protokol.
- Literatur terbuka, baik laporan kasus maupun review, kini sudah diuji dari dua sisi dan **tidak dapat memberikan input yang
  kaya**. Pertanyaan yang tersisa ("seberapa baik alat ini bila fitur diisi lengkap oleh radiolog?") hanya bisa dijawab
  dengan **set kasus praktik** yang fiturnya dibaca dari gambar.
