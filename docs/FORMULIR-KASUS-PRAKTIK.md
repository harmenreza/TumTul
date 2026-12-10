# Formulir Kasus Praktik — Kamus Data dan Alur

**Versi formulir:** 1.0 · **Fitur:** v1.3.0 (identik dengan aplikasi) · **Tanggal:** 2026-11-10
**Formulir:** artifact "TumTul Kasus Praktik" (sumber `web/form_template.html`, dibangun oleh `tools/build_form.py` → `web/form.html`)

Formulir ini mengumpulkan pembacaan radiolog atas kasus praktik terbukti histologi, untuk validasi TumTul pada
input yang dibaca langsung dari citra (rekomendasi laporan v3 dan v4). Protokol validasi praktik dan izin komite etik
tetap diperlukan sebelum data pasien sungguhan dimasukkan.

## 1. Peran dan akses

| Peran | Akses artifact | Dapat melihat | Dapat menulis |
|---|---|---|---|
| Koordinator | Pemilik / Editor | Daftar kasus, diagnosis rujukan, semua pembacaan | Daftar kasus, diagnosis rujukan |
| Pembaca | Kontributor | Daftar kasus, pembacaannya sendiri | Pembacaannya sendiri |
| Penonton | Viewer | — | — |

Aturan basis data artifact: `worklist` (baca: Kontributor, tulis: Editor), `truth` (baca/tulis: Editor),
`readings` (baca/tulis: Editor), `readings/{self}` (baca/tulis: pembaca untuk subtree miliknya sendiri). Sudah diuji:
pengguna tingkat Kontributor tidak dapat membaca `truth` dan tidak dapat menulis `worklist`.

Koordinator sebaiknya tidak menjadi pembaca. Pemilik artifact secara teknis dapat membaca semua data.

## 2. Privasi

- Tidak ada nama, nomor rekam medis, tanggal lahir, atau tanggal pemeriksaan. Usia dicatat sebagai kelompok usia saja; tahun histologi opsional.
- Kode kasus (mis. `TT-P-001`) diberikan koordinator; tabel pasangan kode–rekam medis disimpan terpisah di rumah sakit, tidak di formulir.
- Teks bebas ditolak bila memuat ≥ 6 digit berurutan, pola tanggal, atau kata "No. RM"/"rekam medis"/"MRN"/"NIK".
- Data disimpan di basis data artifact claude.ai (layanan awan pihak ketiga). Nyatakan hal ini dalam pengajuan etik.

## 3. Kamus data

### `worklist/<kode>` (koordinator)
| Field | Tipe | Isi |
|---|---|---|
| `case_code` | teks | Kode kasus |
| `included` | boolean | Diikutkan dalam analisis |
| `exclusion_reason` | enum | `no_radiograph`, `out_of_scope`, `no_histology`, `treated`, `other` |
| `added_at` | tanggal | Tanggal entri (bukan tanggal pasien) |

### `truth/<kode>` (koordinator; tersembunyi dari pembaca)
| Field | Tipe | Isi |
|---|---|---|
| `truth_entity_id` | id entitas KB, atau `other:<teks>` | Diagnosis histopatologi |
| `confirmation` | enum | `core_biopsy`, `open_biopsy`, `curettage_excision`, `resection` |
| `histology_year` | angka | Opsional |
| `notes` | teks | Tanpa identitas |

### `readings/<id pengguna>` dan `readings/<id pengguna>/cases/<kode>` (pembaca)
| Field | Tipe | Isi |
|---|---|---|
| `reader_code` | teks | Kode pembaca, mis. `R1` (di dokumen induk dan tiap pembacaan) |
| `features` | objek | Kunci dan nilai **sama persis** dengan `data/features.json` v1.3.0; fitur yang tidak diisi tidak dicatat (= tidak diketahui/ragu). `clinical_flags` berupa daftar. |
| `imaging` | daftar | `radiograph`, `ct`, `mri` yang tersedia saat membaca |
| `quality` | enum | `adequate`, `limited` |
| `ddx` | daftar ≤ 3 | Banding pembaca berurutan, id entitas KB atau `other` |
| `confidence` | 1–5 | Keyakinan terhadap banding pertama |
| `attested` | boolean | Pernyataan blinding (wajib untuk final) |
| `status` | enum | `draft`, `final` (final terkunci di formulir) |
| `form_version`, `features_version`, `saved_at`, `submitted_at` | teks | Jejak versi dan tanggal entri |

Syarat minimal untuk final: pernyataan blinding, kelompok usia, tulang, densitas, banding pertama, keyakinan.
Aturan isian (ketergantungan dan pasangan yang saling meniadakan) sama dengan aplikasi; lihat `docs/SKEMA-DIAGNOSIS.md` §2.

## 4. Ekspor

Tab Koordinator mengekspor pembacaan final pada kasus yang diikutkan dan sudah berdiagnosis, satu baris per kasus × pembaca,
sebagai JSON (format `tools/validate_cases.py`: `case_id`, `truth_entity_id`, `features`, ditambah `reader_ddx`,
`reader_confidence`, dll.) atau CSV. File JSON dapat ditaruh di `data/validation/raw_p1/` lalu dijalankan
`python3 tools/validate_cases.py p1`. Format ini sudah diuji melalui skrip tersebut.

Data juga dapat dibaca langsung dari basis data artifact untuk analisis, tanpa ekspor manual.

## 5. Analisis yang dimungkinkan

- Kinerja TumTul (Top-1/3/5) pada fitur yang dibaca radiolog dari citra.
- Kinerja pembaca (banding sendiri) dibanding TumTul pada kasus yang sama.
- Kesepakatan antar-pembaca per fitur (kappa) bila satu kasus dibaca ≥ 2 pembaca.
