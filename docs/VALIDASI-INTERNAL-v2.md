# Validasi Internal v2 — Set Konfirmasi (bobot v0.5.0, tidak diubah)

**Tanggal uji:** 2026-11-10 · **KB:** v0.5.0 · **Set kasus:** `data/validation/cases_v2.json` (74 kasus baru, 2 per entitas) ·
**Skrip:** `python3 tools/validate_cases.py v2` · **Tabel lengkap:** `data/validation/results_v2.md`

## 1. Desain

Sama dengan v1 (`docs/validation-brief.md` + adendum `validation-brief-v2.md`): laporan kasus open
access di PMC dengan deskripsi radiograf polos dan konfirmasi histopatologi, dikodekan buta oleh
sembilan pengode independen dengan kutipan bukti per fitur. Perbedaan dari v1:

- **Uji konfirmasi murni.** Bobot v0.5.0 (hasil koreksi post-hoc v1) **tidak diubah** setelah melihat hasil.
  Semua temuan di §4 adalah hipotesis untuk v0.6, yang nantinya diuji pada set v3.
- 74 kasus baru (PMCID v1 dikecualikan), dua per entitas dengan lokasi/usia berbeda; 37 entitas lengkap,
  termasuk infark tulang (1 dengan biopsi, 1 konfirmasi pencitraan) dan enostosis (1 biopsi vertebra, 1 osteopoikilosis).
- Pengode diminta memilih kasus **se-tipikal mungkin** — meski begitu 32/74 tetap ditandai atipikal, karena
  laporan kasus memang diterbitkan untuk presentasi yang tidak biasa. Rata-rata **7,6 fitur** terkodekan dari 13.

## 2. Hasil

| Subset | n | Top-1 | Top-3 | Top-5 | Tersingkir |
|---|---|---|---|---|---|
| **Semua kasus** | 74 | 39% | 68% | 76% | 6 |
| Tipikal | 42 | 52% | 74% | 83% | 1 |
| Atipikal | 32 | 22% | 59% | 66% | 5 |
| ≥ 8 fitur terkodekan | 35 | 49% | 74% | 83% | 4 |
| < 8 fitur terkodekan | 39 | 31% | 62% | 69% | 2 |
| **Tipikal dan ≥ 8 fitur** | 18 | **72%** | **89%** | **100%** | 0 |

Pembanding v1 (31 kasus, bobot yang sama): Top-1 58%, Top-3 87%, Top-5 90%. Penurunan pada v2 adalah
ukuran kejujuran uji konfirmasi: v1 ikut membentuk bobot, v2 tidak.

Dua entitas yang peringkat 1 pada **kedua** kasusnya: Ewing, parosteal OS, periosteal OS, kondroma
periosteal, kondroblastoma, kista simpel, osteokondroma, fibrous dysplasia. Dua entitas yang gagal pada kedua
kasusnya: hemangioma vertebra (9, 13), geode/ganglion (tersingkir ×2), lipoma intraoseus (tersingkir, 22),
osteomielitis (21, 9), GCTB (2, 2 — keduanya kalah tipis dari clear cell CS/TB).

## 3. Interpretasi

Alat ini bekerja dengan baik ketika radiolog dapat mengkarakterisasi lesi dengan lengkap dan lesi itu
berperilaku khas: pada 18 kasus tipikal dengan ≥ 8 fitur, diagnosis histopatologi selalu ada di lima besar
dan 89% di tiga besar. Kinerja turun tajam bila input jarang (< 8 fitur) atau presentasi atipikal — dan
laporan kasus menumpuk keduanya. Ini berarti angka v2 keseluruhan kemungkinan **meremehkan** kinerja pada
kasus praktik, tetapi juga menunjukkan dengan jelas di mana basis pengetahuan masih lemah (§4).

## 4. Temuan sistematis → hipotesis untuk v0.6 (BELUM diterapkan)

### 4.1 Entitas langka "menumpang" profil litik generik — perlu prior prevalensi
Entitas yang paling sering muncul salah di tiga besar: metastasis (14×), ABC (12×), desmoplastic fibroma
(12×), CMF (11×), kondrosarkoma sentral (10×), limfoma (9×). Desmoplastic fibroma dan spektrum OFD–adamantinoma
(5× salah di peringkat 1) adalah entitas langka yang profilnya "litik, ekspansil, tanpa matriks" sehingga
mencetak skor tinggi pada hampir semua lesi litik. Skema saat ini tidak punya **prior prevalensi**.
**Usulan desain:** satu bobot dasar per entitas dalam skala yang sama — 0 untuk entitas umum, −1 untuk jarang,
−2 untuk sangat jarang (desmoplastic fibroma, clear cell CS, adamantinoma, BPOP, kondroma periosteal,
parosteal/periosteal OS) — dengan sumber epidemiologi (S-01, S-04, S-05, S-06). Ini keputusan desain yang
memerlukan persetujuan pemilik karena menambah satu field pada entitas (`base_prior`) → **perubahan skema data**.

### 4.2 Celah kosakata: pola trabekular hemangioma vertebra
Kedua hemangioma vertebra tipikal gagal (9, 13) karena ciri utamanya — trabekula vertikal kasar
("corduroy"/"honeycomb") — tidak dapat dikodekan. **Usulan nilai baru** `matrix: coarse_trabeculae`
(atau nilai `density`) dengan bobot +3 hemangioma, −2 metastasis/mieloma.

### 4.3 Hard constraint yang terlalu keras (−5 → −2)
- Geode/ganglion intraoseus pada `10-19_open` (−5): ganglion intraoseus memang dijumpai pada remaja → −2.
- Brown tumor dengan `cortex: destruction` (−5): fraktur patologis lagi, seperti pada v1 → −2.
- CMF dengan periosteal `lamellated` (−5): jarang tetapi dilaporkan → −2.
- Lipoma intraoseus `transverse: cortical` (−5): varian intrakortikal ada → −2.

### 4.4 Osteomielitis dewasa kurang dihargai, TB berlebih
Abses Brodie tibia distal pada usia 25 th dengan 10 fitur berada di peringkat 21; TB tulang muncul 3× sebagai
peringkat 1 yang salah (GCTB, hemangioma, kordoma). Hipotesis: osteomielitis `20-39` +1→+2, `endosteal_scalloping`
0→+1; TB `spine_body` +3→+2, `soft_tissue_mass present` +2→+1, `lytic` +3→+2.

### 4.5 GCTB kalah tipis dua kali
V2-17 (52 th, tibia distal) seri 17–17–17 dengan clear cell CS dan geode; V2-18 (23 th, ulna distal) 16 vs TB 17.
Hipotesis: GCTB `bone_class long_bone` +2→+3 (lokasi juxta-artikular tulang panjang adalah >80% kasus).

### 4.6 Ambiguitas pengodean (bukan kesalahan bobot)
V2-15 (BPOP) dikodekan `juxtacortical_continuous` mengikuti badan teks yang bertentangan dengan abstraknya;
dengan pengodean sesuai abstrak kasus ini peringkat 1. Mendukung aturan brief: bila teks bertentangan, kodekan
`unknown`.

## 5. Tindak lanjut v0.6.0 (disetujui pemilik 2026-11-10) — hasil post-hoc

Semua butir §4 diterapkan: prior prevalensi (skema v1.1.0, `base_prior`), nilai `matrix: coarse_trabeculae`,
empat hard constraint dilonggarkan ke −2, bobot osteomielitis/TB/GCTB, dan infark `flat_bone` −2
(dari regresi smoke test). Angka di bawah **post-hoc** terhadap v2 dan harus dikonfirmasi pada set v3.

| Set | v0.5.0 | **v0.6.0** |
|---|---|---|
| v2 (n=74) Top-1 / Top-3 / Top-5 | 39 / 68 / 76% | **45 / 70 / 76%** |
| v2 tersingkir hard constraint | 6 | **2** (BPOP dengan pengodean kontradiktif; geode IC + massa) |
| v1 (n=31, regresi) Top-1 / Top-3 / Top-5 | 58 / 87 / 90% | 58 / 84 / 87% |
| Smoke test (20 vignette) | 19/20 (1 seri disengaja) | 20/20 (seri dihitung lulus) |

Penurunan kecil pada v1 berasal dari prior −2 untuk desmoplastic fibroma (V1-23: 4 → 10) — konsekuensi
yang diterima dari prior prevalensi: entitas sangat jarang memang tidak seharusnya mudah masuk lima besar
tanpa fitur pembeda yang kuat.

- Prototipe layak dibagikan ke rekan dengan catatan di tab Tentang.
- Perubahan bobot berikutnya diuji pada **set v3** baru; v1 + v2 menjadi uji regresi (`validate_cases.py v1|v2`).
- Set praktik (fitur dibaca dari gambar oleh radiolog, kasus berturut-turut) tetap menjadi validasi yang menentukan.
