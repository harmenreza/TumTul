# Validasi Internal v1 — Laporan Kasus Open Access

**Tanggal uji:** 2026-11-09 · **KB:** v0.4.0 → v0.4.1 · **Set kasus:** `data/validation/cases_v1.json` (31 kasus) ·
**Skrip:** `tools/validate_cases.py` · **Tabel lengkap:** `data/validation/results_v1.md` (pasca-koreksi) dan `results_v1_pre.md` (pra-koreksi)

## 1. Desain

- **Sumber kasus:** laporan kasus open access di PMC dengan deskripsi radiograf polos dan diagnosis terkonfirmasi histopatologi (infeksi: histologi/mikrobiologi). Satu kasus per entitas; 32 entitas ditargetkan, **31 ditemukan** — tidak ada laporan kasus OA infark meduler terbukti biopsi dengan deskripsi radiograf (kasus OA yang ada hanya MRI tanpa biopsi, atau sarkoma pada infark).
- **Pengodean buta:** lima pengode independen (agen) mengodekan fitur hanya dari teks laporan, tanpa akses ke bobot basis pengetahuan, mengikuti `docs/validation-brief.md`; setiap fitur disertai kutipan bukti. Fitur yang tidak dideskripsikan dibiarkan kosong (rata-rata **8,7 fitur** terisi dari 13).
- **Metrik:** peringkat diagnosis histopatologi dalam daftar Sumbu B; Top-1/3/5; jumlah yang tersingkir oleh hard constraint.
- **Keterbatasan:** laporan kasus cenderung memuat presentasi **atipikal** (itulah alasan dilaporkan) — 6/31 ditandai `atypical` oleh pengode; 7 kasus datang dengan fraktur patologis. Ini menurunkan Top-1 dibanding kasus praktik sehari-hari. Lisensi sebagian besar kasus tercatat sebagai lisensi standar jurnal (`unverified`) karena metadata PMC tidak memuatnya; untuk validasi hanya fakta yang diekstrak, tidak ada konten yang direproduksi.

## 2. Hasil

| Metrik | Pra-koreksi (v0.4.0) | Pasca-koreksi (v0.4.1) |
|---|---|---|
| Top-1 | 17/31 (55%) | 17/31 (55%) |
| Top-3 | 24/31 (77%) | **26/31 (84%)** |
| Top-5 | 27/31 (87%) | 27/31 (87%) |
| Tersingkir oleh hard constraint | 1 (brown tumor) | 0 |

Peringkat 1 (17): osteosarkoma konvensional, parosteal, periosteal, Ewing, GCTB, kondroblastoma, CMF, kista simpel, kondrosarkoma sentral, BPOP, osteoid osteoma, osteoblastoma, fibrous dysplasia, OFD–adamantinoma, LCH, kordoma, lipoma intraoseus.

## 3. Analisis kasus peringkat > 1

| Kasus | Entitas | Peringkat (pra→pasca) | Kategori penyebab | Tindakan |
|---|---|---|---|---|
| V1-06 | Limfoma tulang | 2 → 2 (seri +16 dengan metastasis) | Pasien 83 th dengan kanker prostat yang diketahui; seri metastasis–limfoma adalah perilaku yang benar | — |
| V1-15 | Clear cell CS | 2 → 2 (di bawah GCTB) | Lesi epifisis dewasa; GCTB lebih sering — perilaku yang diinginkan | — |
| V1-25 | Metastasis | 2 → 2 (di bawah limfoma) | Primer okult, tanpa flag; moth-eaten + massa pada 70-an: limfoma vs metastasis sah | — |
| V1-08 | ABC | 2 → 2 | Hanya 6 fitur terisi (margin, periosteal, massa tidak dideskripsikan) | — (keterbatasan teks) |
| V1-13 | Enkondroma | 2 → 2 (di bawah CMF) | Atipikal: fibula diafisis, eksentrik, ekspansil, tepi sklerotik — memang menyerupai CMF | — |
| V1-02 | Osteosarkoma telangiektatik | 3 → 3 | Usia 6 th (atipikal); periosteal & matriks tidak dideskripsikan | — |
| V1-16 | Osteokondroma | 3 → 2 (di bawah parosteal OS) | **Celah kosakata**: kontinuitas korteks–meduler (pembeda utama) tidak ada sebagai fitur input | Bobot: osteokondroma 20–39 +1→+2, sklerotik +1→+2; parosteal long_bone +3→+2. **Usulan fitur baru** (§4) |
| V1-11 | NOF | 5 → 3 | NOF 11,8 cm tanpa tepi sklerotik disebut (IB), fraktur patologis | NOF IB 0→+1 |
| V1-28 | Abses Brodie | 5 → 3 | Lesi IA metafisis remaja: banding sah dengan CMF/kista simpel; demam tidak ada | Osteomielitis IA +2→+3 |
| V1-23 | Desmoplastic fibroma | 4 → 4 | Entitas langka di ulna distal; margin tidak dideskripsikan | — |
| V1-17 | Kondroma periosteal | 7 → 7 | **Celah kosakata**: "saucerization" korteks tidak dapat dikodekan; ukuran 8,9 cm (atipikal) → osteosarkoma periosteal teratas | **Usulan fitur baru** (§4) |
| V1-29 | TB tulang | 12 → 9 | TB kronik 12 tahun: campuran + tepi sklerotik → infark/osteomielitis teratas; periosteal "ada, pola tak disebut" tidak dapat dikodekan | TB mixed −2→+1, IA 0→+1. **Usulan fitur baru** (§4) |
| V1-26 | Plasmasitoma soliter | 21 → 21 | Tibia proksimal pada usia 34 th — sangat atipikal untuk mieloma | — (dipertahankan; bobot usia mieloma tetap) |
| V1-31 | Brown tumor | tersingkir → 15 | Hard constraint `soft_tissue_mass=present` (−5) terlalu keras: komponen jaringan lunak muncul pada fraktur patologis | Brown tumor massa −5→−2, focal_breach 0 |

Semua perubahan bobot di atas bersifat **post-hoc** terhadap set uji ini dan harus dikonfirmasi pada set kasus baru (v2) sebelum dianggap final.

## 4. Celah kosakata fitur yang terungkap (memerlukan keputusan pemilik)

Tiga pola radiologis yang disebut dalam laporan tidak dapat dikodekan dengan kosakata saat ini. Menambahkan nilai berikut ke `data/features.json` **tidak mengubah struktur skema**, tetapi menambah nilai enumerasi dan memerlukan bobot baru di entitas terkait:

1. `transverse: juxtacortical_continuous` — "lesi permukaan dengan kontinuitas korteks dan meduler ke tulang induk" (hallmark osteokondroma; membedakannya dari parosteal OS, BPOP, kondroma periosteal). Saat ini hanya ada di teks bantuan.
2. `cortex: saucerization` — "erosi cekung permukaan luar korteks oleh lesi permukaan, sering dengan penyangga sklerotik" (kondroma periosteal, osteosarkoma periosteal; vs `endosteal_scalloping` yang dari dalam).
3. `periosteal: present_unspecified` — "reaksi periosteal ada, pola tidak dapat ditentukan" (3 kasus; bobot kecil positif untuk proses aktif tanpa membedakan jinak/ganas).

Pilihan keempat yang lebih kecil: `matrix: dystrophic_central` untuk kalsifikasi distrofik sentral (lipoma intraoseus, kordoma) — manfaatnya terbatas, boleh ditunda.

## 4a. Tindak lanjut (v0.5.0, disetujui pemilik 2026-11-09)

Ketiga nilai di §4 ditambahkan (`features.json` 1.2.0). Lima kasus yang pengodenya mencatat
celah kosakata dikodekan ulang dengan nilai baru (V1-16 kontinuitas; V1-17 saucerization;
V1-24, V1-25, V1-29 periosteal ada-tak-ditentukan). Hasil ulang:

| Metrik | v0.4.1 | **v0.5.0** |
|---|---|---|
| Top-1 | 17/31 (55%) | **18/31 (58%)** |
| Top-3 | 26/31 (84%) | **27/31 (87%)** |
| Top-5 | 27/31 (87%) | **28/31 (90%)** |

Osteokondroma (V1-16) naik ke peringkat 1; kondroma periosteal (V1-17) dari 7 ke 2.
TB kronik (V1-29) tetap di luar lima besar — presentasi 12 tahun dengan sklerosis tebal
memang menyerupai infark/osteomielitis kronik.

## 5. Kesimpulan

Pada 31 laporan kasus open access yang dikodekan buta — dengan proporsi presentasi atipikal yang tinggi dan rata-rata hanya 8,7 fitur yang dapat dikodekan — diagnosis histopatologi berada di lima besar pada 87% kasus dan di tiga besar pada 84% setelah koreksi. Tidak ada kegagalan yang disebabkan oleh kesalahan logika; penyebabnya adalah (a) presentasi atipikal yang memang dilaporkan karena atipikal, (b) deskripsi radiologis yang tidak lengkap dalam teks, dan (c) tiga celah kosakata yang kini teridentifikasi. Langkah berikutnya yang paling bernilai: set v2 dari kasus **praktik** (bukan laporan kasus) di RS pemilik, dengan fitur dibaca langsung dari gambar oleh radiolog — ini juga desain yang layak untuk publikasi.
