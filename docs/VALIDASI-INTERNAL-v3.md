# Validasi Internal v3 — Uji Konfirmasi Terdaftar (KB v0.6.0)

**Tanggal:** 2026-11-10 · **Protokol:** `docs/VALIDASI-v3-PROTOKOL.md` (didaftarkan sebelum pengodean; Amandemen 1 sebelum analisis) ·
**KB:** snapshot v0.6.0 (`data/validation/kb_snapshot_v0.6.0.json`) · **Data:** `data/validation/cases_v3.json`, `results_v3.md`, `results_v3_noprior.md`

## 1. Ringkasan

**KB v0.6.0 tidak memenuhi kriteria primer yang didaftarkan.** Top-3 pada 52 kasus baru adalah 48% (ambang ≥ 75%).
Sesuai protokol, bobot **tidak diubah** setelah hasil ini.

Penyebab dominan bukan kesalahan logika, melainkan komposisi set. Aturan pemilihan kuasi-berturut-turut menghasilkan
63% kasus atipikal (v1: 16%, v2: 43%), dan rata-rata hanya 6,0 fitur yang dapat dikodekan dari teks (v1: 8,8; v2: 7,6).
Meski begitu, v3 juga menunjukkan kelemahan basis pengetahuan yang nyata (§5). Kedua hal ini harus dibaca bersama.

## 2. Kepatuhan protokol

- 52/52 slot terisi oleh tujuh pengode buta; tidak ada PMCID duplikat di dalam v3 maupun dengan v1/v2; tidak ada eksklusi pasca-hoc.
- Lima kasus tersingkir hard constraint diaudit terhadap kutipan bukti. Kelimanya dikodekan **sesuai teks**:
  kordoma ekstra-aksial femur distal (V3-22), kista tulang simpel usia 60 th (V3-34), osteosarkoma usia 9 th dengan tepi
  sklerotik Lodwick IA (V3-09), BPOP radiolusen usia 67 th (V3-46), kondroblastoma destruktif dengan massa jaringan lunak (V3-06).
  Kasus-kasus ini dilaporkan justru karena sangat tidak lazim.
- Keputusan pengode yang patut dicatat (tidak mengubah analisis): beberapa kasus tangan/kaki/rahang dilewati
  berdasarkan aturan lokasi brief; konfirmasi mieloma V3-19/20/21 dari biopsi sumsum, bukan lesi; V3-03 dari makalah
  rekurensi (hanya citra pra-terapi yang dikodekan).

## 3. Hasil terhadap kriteria

| # | Titik akhir | Ambang | Hasil | Status |
|---|---|---|---|---|
| P1 | Top-3, semua kasus (n=52) | ≥ 75% | **48%** (25/52) | **Gagal** |
| S1 | Top-3, tipikal dengan ≥ 8 fitur | ≥ 85% | n = 1 (100%) | Tidak dapat dinilai |
| S2 | Top-1, semua kasus | ≥ 50% | 21% (11/52) | Gagal |
| S3 | Tersingkir hard constraint | ≤ 2 | 5 | Gagal |
| S4 | Efek prior (Top-3 dengan vs tanpa `base_prior`) | selisih ≥ 0 | 25 vs 25 (Top-1 +1, Top-5 +1) | Lulus |

Top-5: 58% (30/52).

## 4. Analisis stratifikasi (deskriptif)

| Subset | n | Top-1 | Top-3 | Top-5 |
|---|---|---|---|---|
| Semua | 52 | 21% | 48% | 58% |
| Tipikal | 19 | 42% | 68% | 84% |
| Atipikal | 33 | 9% | 36% | 42% |
| ≥ 8 fitur | 13 | 23% | 54% | 54% |
| < 8 fitur | 39 | 21% | 46% | 59% |
| Prior 0 (entitas umum) | 38 | 24% | 50% | 58% |
| Prior −1 | 8 | 12% | 25% | 50% |
| Prior −2 | 6 | 17% | 67% | 67% |
| Sensitivitas: cakupan lokasi v1 (Amandemen 1) | 41 | 22% | 41% | 54% |

**Skor seri.** Peringkat dihitung dari posisi dalam daftar terurut; skor seri dipecah menurut urutan abjad entitas
(sama untuk v1–v3). Dengan peringkat sadar-seri (diagnosis benar dihitung setara dengan entitas lain berskor sama),
Top-3 v3 menjadi 56%, v2 73%, v1 87%. Ini deskriptif dan tidak mengubah status P1.

**Tren lintas set pada KB yang sama (v0.6.0):**

| Set | % atipikal | Fitur rata-rata | Top-3 semua | Top-3 tipikal |
|---|---|---|---|---|
| v1 (n=31) | 16% | 8,8 | 84% | 88% |
| v2 (n=74) | 43% | 7,6 | 70% | 81% |
| v3 (n=52) | 63% | 6,0 | 48% | 68% |

Kinerja turun seiring naiknya proporsi kasus atipikal dan berkurangnya fitur yang terkodekan. Pada v3 bahkan kasus
tipikal pun hanya punya sedikit fitur, sehingga S1 tidak dapat dinilai.

## 5. Kelemahan basis pengetahuan yang terlihat (hipotesis untuk v0.7, BELUM diterapkan)

Entitas yang paling sering muncul salah di peringkat 1 pada v1 + v2 + v3 (157 kasus):

| Entitas | Salah di peringkat 1 | Penilaian |
|---|---|---|
| Metastasis | 16× | Sebagian wajar: pada usia > 40 dengan input sedikit, metastasis memang banding terdepan. Seri dengan mieloma pada V3-19/20/21 secara klinis benar. |
| GCTB | 13× | Mungkin terkoreksi berlebihan di v0.6 (`long_bone` +2 → +3). Kandidat untuk dikembalikan. |
| CMF | 9× | Tetap mendominasi profil "litik eksentrik metafisis remaja" meski prior −1. Bobot IA +3, eksentrik +3, metadiafisis +3 terlalu murah hati untuk entitas langka. |
| Ewing | 8× | Banyak sebagai pesaing sah (osteomielitis, LCH, osteosarkoma). |
| Kista tulang simpel | 7× | Menang pada lesi litik metafisis anak dengan input sedikit. |

Dua usulan non-bobot:
1. **Tampilkan seri secara eksplisit** di UI (entitas berskor sama dikelompokkan dengan peringkat yang sama), karena
   pemecah seri menurut abjad tidak bermakna klinis.
2. **Peringatan input jarang**: bila kurang dari ±6 fitur diisi, tampilkan bahwa peringkat masih didominasi usia dan
   lokasi dan belum informatif. Di v3, ¾ kasus berada di bawah ambang ini.

## 6. Kesimpulan dan rekomendasi

1. **Klaim akurasi apa pun belum dapat dibuat.** Angka v1/v2 dipengaruhi penyetelan post-hoc, dan uji terdaftar v3 gagal
   memenuhi kriteria primer. Prototipe tetap dapat dibagikan sebagai **alat edukasi** yang menampilkan penalaran dan
   sumber, tanpa angka kinerja.
2. **Laporan kasus open access sudah mencapai batas sebagai instrumen validasi.** Pemilihan yang jujur (kuasi-berturut-turut)
   menghasilkan sebagian besar kasus atipikal dengan deskripsi radiologis yang tipis. Set seperti ini tidak mewakili
   pemakaian yang dituju, yaitu radiolog yang membaca gambar langsung dan mengisi 10+ fitur. Penambahan set laporan kasus
   tidak akan menjawab pertanyaan yang tersisa.
3. **Validasi yang menentukan adalah set kasus praktik:** kasus terbukti biopsi berturut-turut dari RS pemilik, fitur
   dibaca dari gambar oleh radiolog yang buta terhadap diagnosis, dengan protokol terdaftar seperti v3. Ini memerlukan
   izin komite etik untuk data retrospektif tanpa identitas.
4. Perubahan v0.7 (§5) sebaiknya disiapkan tetapi **baru dinilai pada set praktik**, bukan pada v1–v3. v1–v3 tetap dipakai
   sebagai uji regresi.
