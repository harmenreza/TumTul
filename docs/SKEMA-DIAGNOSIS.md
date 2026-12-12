# Skema Diagnosis Banding Tumor Tulang Berbasis Pencitraan

**Versi:** 0.6.3 · **Tanggal:** 2026-11-10 · **Status:** 37 entitas; skema data v1.1.0 (prior prevalensi); bobot v0.6.0 (tidak berubah sejak uji terdaftar v3 dan v4, keduanya tidak memenuhi kriteria primer); aturan isian UI v0.6.3

Dokumen ini adalah fondasi konten dan logika untuk aplikasi referensi. Semua fakta
diagnostik di sini dinyatakan ulang dengan kata-kata sendiri dari sumber terbuka yang
tercantum di `data/sources.json` (kode `S-xx`). Tidak ada teks sumber yang disalin.

---

## 0. Prinsip yang mengikat seluruh skema

1. **Alat referensi/edukasi, bukan alat diagnostik.** Keluaran selalu berupa *daftar
   peringkat* dengan skor relatif dan alasan per fitur — tidak pernah satu diagnosis.
2. **Alasan ditampilkan.** Setiap entitas dalam daftar peringkat menunjukkan fitur mana
   yang menaikkan atau menurunkan skornya, dan kode sumber untuk setiap pernyataan.
3. **Dua sumbu keluaran yang dipisahkan:**
   - **Sumbu A — Agresivitas lesi** (jinak-tampak vs agresif-tampak), dinilai dari margin
     Lodwick–Madewell, korteks, reaksi periosteal, dan massa jaringan lunak. Ini adalah
     penilaian *perilaku biologis*, bukan histologi (S-01, S-02, S-03).
   - **Sumbu B — Entitas yang kompatibel**, diperingkat dengan skor fitur (bagian 4).
   Keduanya ditampilkan bersama karena lesi jinak dapat tampak agresif dan sebaliknya
   (S-01, S-07).
4. **Tidak menganalisis gambar, tidak menyimpan data pasien.** Input hanya pilihan fitur
   yang dibaca sendiri oleh pengguna.
5. **Konteks Indonesia.** Presentasi stadium lanjut lebih sering; sistem skor lokal
   (MXSS, RS Dr. Soetomo) menekankan parameter korteks, zona transisi, periosteal, dan
   bulging jaringan lunak (S-12). Tuberkulosis tulang dan osteomielitis kronik wajib
   masuk daftar banding lesi agresif.

---

## 1. Alur penilaian bertahap (langkah yang diikuti aplikasi)

| Langkah | Fitur | Mengapa penting | Sumber |
|---|---|---|---|
| 0 | Usia, multiplisitas, riwayat keganasan/klinis | Prior probability terbesar berasal dari usia; lesi multipel menyempitkan banding drastis | S-01, S-04, S-05, S-06 |
| 1 | Lokasi: tulang, posisi longitudinal, posisi transversal | "Location, location, location" — distribusi sumsum merah dan zona pertumbuhan menentukan predileksi | S-01, S-04 |
| 2 | Densitas: litik / campuran / sklerotik | Menentukan cabang banding yang dipakai; Lodwick tidak berlaku untuk lesi sklerotik murni | S-01 |
| 3 | Margin / zona transisi (Lodwick–Madewell; modifikasi Caracciolo) | Proksi laju pertumbuhan; fitur paling berbobot dalam model prediksi keganasan | S-01, S-02, S-03, S-08, S-09 |
| 4 | Korteks & komponen ekstraoseus | Scalloping/ekspansi = lambat; destruksi + massa = agresif (dengan pengecualian) | S-01, S-07, S-08 |
| 5 | Reaksi periosteal | Non-agresif (solid, shell) vs agresif (lamelar, spikulasi, Codman) | S-01, S-15 |
| 6 | Matriks: osteoid / kondroid / ground-glass / tidak ada | Petunjuk garis diferensiasi; ketiadaan matriks tidak menyingkirkan | S-01, S-18 |
| 7 | (Opsional) ukuran, petunjuk klinis | Penyempit tambahan | S-16, S-17 |

---

## 2. Definisi variabel input (enumerasi)

Nilai `unknown` selalu diperbolehkan dan **tidak** mengubah skor.

**Aturan isian di UI (v0.6.0; diperluas v0.6.3 atas keputusan pemilik).** Aturan ini hanya mencegah masukan yang
mustahil menurut definisi; kombinasi yang sekadar jarang tetap boleh dan ditangani bobot.

*Ketergantungan (fitur nonaktif):*
- `longitudinal` hanya aktif bila `bone_class = long_bone`.
- `margin_lodwick` hanya aktif bila `density ∈ {lytic, mixed}` **dan** `transverse ∉ {juxtacortical_surface,
  juxtacortical_continuous}`. Lodwick menilai batas lesi intrameduler dengan tulang induk; pada lesi permukaan
  tidak ada zona transisi semacam itu (v0.6.3).

*Pasangan nilai yang saling meniadakan (pilihan terakhir berlaku; nilai lama dikosongkan dengan pemberitahuan):*
- `transverse ∈ {juxtacortical_surface, juxtacortical_continuous}` × `cortex = endosteal_scalloping`: scalloping
  endosteal berasal dari proses intrameduler (v0.6.3).
- `transverse = juxtacortical_continuous` × `density = lytic`: lesi yang korteks dan medulanya menyambung dengan
  tulang induk berisi tulang, tidak litik murni (v0.6.3).

*Ditelaah dan sengaja tidak diblokir (v0.6.3), karena mungkin secara klinis dan/atau muncul di kasus uji v1–v4:*
litik × matriks osteoid/kondroid/ground-glass (12 kasus; lazim ditulis "lesi litik dengan kalsifikasi");
intrameduler × saucerization (saucerization pada sarkoma Ewing); sklerotik × scalloping/ekspansi (osteoblastoma,
Paget); massa jaringan lunak × korteks utuh (tumor sel bulat kecil); korteks utuh × reaksi periosteal agresif;
tepi IA × destruksi korteks; moth-eaten/permeatif × ekspansi (mieloma); `periosteal = shell` × korteks apa pun
(tumpang tindih makna dengan `expansion_shell`, bukan kontradiksi).

Nilai fitur yang bergantung dikosongkan otomatis saat fitur induknya berubah; nilai `not_applicable` tetap ada
di basis pengetahuan untuk kompatibilitas tetapi tidak ditawarkan di UI. Pemindai referensi
(`tools/score_smoke.py`) tidak menerapkan aturan UI; tiga kasus regresi lama berisi pasangan yang kini tidak dapat
diisi di UI (V2-39 dan V4-02: sklerotik + Lodwick; V1-17: permukaan + Lodwick).

| Variabel | Nilai |
|---|---|
| `age_group` | `0-9` (fisis terbuka), `10-19_open`, `10-19_closed`, `10-19_unknown` (fisis tidak dapat dinilai), `20-39`, `40-59`, `60+` — status lempeng pertumbuhan menyatu di sini sejak v0.3.1 |
| `multiplicity` | `solitary`, `multiple` |
| `bone_class` | `long_bone`, `small_tubular_hand_foot`, `flat_bone` (pelvis, skapula, iga, kalvaria), `spine_body`, `spine_posterior`, `sacrum`, `clavicle`, `calcaneus`, `patella`, `craniofacial` |
| `longitudinal` | `epiphysis_apophysis`, `metaphysis`, `metadiaphysis`, `diaphysis`, `not_applicable` |
| `transverse` | `central`, `eccentric`, `cortical`, `juxtacortical_surface`, `juxtacortical_continuous` (permukaan dengan kontinuitas korteks–meduler; v0.5.0) |
| `density` | `lytic`, `mixed`, `sclerotic` |
| `margin_lodwick` | `IA`, `IB`, `IC`, `II`, `III`, `not_applicable` (lesi sklerotik) |
| `cortex` | `intact`, `endosteal_scalloping`, `expansion_shell`, `focal_breach`, `destruction`, `saucerization` (erosi cekung permukaan luar oleh lesi permukaan; v0.5.0) |
| `soft_tissue_mass` | `absent`, `present` |
| `periosteal` | `none`, `solid_thin`, `shell`, `lamellated`, `spiculated` (hair-on-end / sunburst), `codman`, `present_unspecified` (ada, pola tidak dapat ditentukan; v0.5.0 — bobot +1 untuk entitas yang menghargai pola periosteal apa pun, −2 untuk entitas yang kuat mengharapkan tidak ada, 0 selebihnya) |
| `matrix` | `none`, `osteoid`, `chondroid`, `ground_glass`, `coarse_trabeculae` (trabekula vertikal kasar — hemangioma vertebra; v0.6.0) |
| `size_cm` | `<2`, `2-5`, `>5` (opsional) |
| `clinical_flags` | `night_pain_nsaid_relief`, `known_primary_malignancy`, `fever_or_infection_signs` (opsional, boleh lebih dari satu) |

---

## 3. Tabel referensi fitur → entitas

Notasi bobot yang dipakai di tabel dan di basis pengetahuan:
**+3** ciri khas/hallmark · **+2** tipikal · **+1** kompatibel · **0** netral ·
**−2** tidak lazim · **−5** hampir eksklusi (hard constraint).

### 3.1 Usia (prior)

Ringkasan dari S-01, S-04 (420 kasus pediatrik), S-05 (SEER), S-06:

| Kelompok | Entitas yang menonjol (+2/+3) | Jarang (−2) |
|---|---|---|
| 0–9 | Kista tulang simpel, ABC, LCH (eosinophilic granuloma), osteomielitis, Ewing sarcoma, NOF/fibrous cortical defect, osteokondroma, fibrous dysplasia | GCTB (−5 jika fisis terbuka), kondrosarkoma, metastasis karsinoma, mieloma |
| 10–19 | Osteosarkoma konvensional (puncak), Ewing, osteoid osteoma, osteoblastoma, kondroblastoma, ABC, NOF, kista simpel, osteokondroma, fibrous dysplasia, kondromiksoid fibroma | GCTB sebelum penutupan fisis, mieloma, metastasis |
| 20–39 | GCTB (puncak 20–40), enkondroma, osteoid osteoma, ABC, fibrous dysplasia, adamantinoma, kondroblastoma akhir, Ewing dewasa muda (tulang pipih), hemangioma | Mieloma, metastasis (masih mungkin, +0) |
| 40–59 | Kondrosarkoma (puncak 30–60), metastasis, mieloma/plasmasitoma, limfoma, kordoma, enkondroma, infark, Paget (awal) | Kista simpel, ABC primer, kondroblastoma, NOF aktif |
| 60+ | Metastasis (terbanyak), mieloma, kondrosarkoma, Paget, osteosarkoma sekunder (Paget/radiasi), limfoma, kordoma | Hampir semua tumor jinak primer (−2); Ewing (−5) |

Aturan kunci: tumor jinak primer jarang pertama kali ditemukan setelah usia 40;
pada usia >40 metastasis, mieloma, dan limfoma masuk banding untuk lesi metafisis maupun
diafisis (S-01).

**Usia × lempeng pertumbuhan (v0.3.1).** Dekade 10–19 dipecah menjadi tiga nilai agar
status fisis tidak pernah bertentangan dengan usia. Nilai `10-19_unknown` memakai bobot
dekade; `_open` dan `_closed` mewarisinya kecuali ada override eksplisit
(`PHYSIS_OVERRIDES` di generator), antara lain: GCTB terbuka −5 / tertutup +2;
kondroblastoma +3 / +1; kista simpel +3 / +1; NOF +3 / +2; ABC, osteokondroma, Ewing, CMF
+3 / +2; LCH, osteomielitis +2 / +1; clear cell chondrosarcoma dan geode −5 / −2
(S-01, S-04, S-06, S-16, S-18, S-23).

### 3.2 Lokasi longitudinal (tulang panjang)

| Posisi | Entitas (+2/+3) | Sumber |
|---|---|---|
| Epifisis / apofisis | Kondroblastoma (fisis terbuka), GCTB (meluas ke subkondral setelah fisis tertutup), geode/ganglion intraoseus, abses Brodie; usia >40: clear cell chondrosarcoma, Paget | S-01, S-16 |
| Metafisis | Mayoritas lesi: osteosarkoma, osteokondroma, kondrosarkoma, kista simpel, ABC, NOF, enkondroma, kondromiksoid fibroma | S-01, S-04 |
| Diafisis | Ewing (anak), adamantinoma, osteofibrous dysplasia, LCH, fibrous dysplasia, osteoid osteoma, kista simpel yang "bermigrasi"; usia >40: metastasis, limfoma, mieloma | S-01 |

### 3.3 Lokasi transversal

| Posisi | Entitas (+2) | Sumber |
|---|---|---|
| Sentral intrameduler | Kista simpel, ABC, LCH, enkondroma, fibrous dysplasia, metastasis, limfoma, mieloma | S-01 |
| Eksentrik | Osteosarkoma, kondroblastoma, kondromiksoid fibroma, GCTB, NOF | S-01 |
| Kortikal | NOF/fibroxanthoma, osteofibrous dysplasia, adamantinoma, osteoid osteoma | S-01 |
| Jukstakortikal / permukaan | Osteoma, osteokondroma (kontinuitas korteks–meduler, +3), kondroma periosteal, BPOP (Nora), osteosarkoma parosteal/periosteal/high-grade surface | S-01, S-15, S-25 |

### 3.4 Tulang spesifik dan pola distribusi

- **Tibia (80–85%)**: adamantinoma; diafisis anterior: osteofibrous dysplasia (S-01).
- **Kalkaneus, lesi lusen berbatas tegas**: kista simpel, lipoma intraoseus, ganglion, pseudocyst (S-01).
- **Tangan/kaki**: enkondroma sangat sering, kondrosarkoma jarang; **pelvis**: sebaliknya (S-01).
- **Tulang pipih & aksial pada dewasa**: Ewing >20 tahun bergeser ke tulang pipih; metastasis, mieloma, limfoma mengikuti sumsum merah (S-01).
- **Kalvaria**: LCH, hemangioma, epidermoid, fibrous dysplasia, metastasis, mieloma; sklerotik: osteoma (S-19).
- **Korpus vertebra**: hemangioma, metastasis, mieloma, kordoma (sakrum/klivus), LCH (vertebra plana); **elemen posterior**: osteoblastoma, ABC, osteoid osteoma (S-20).
- **Klavikula**: proporsi keganasan tinggi pada dewasa; LCH terbanyak pada seri 113 kasus (S-21).

### 3.5 Densitas

| Densitas | Banding utama | Sumber |
|---|---|---|
| Litik berbatas tegas ("bubbly") | Mnemonik FEGNOMASHIC: fibrous dysplasia, enkondroma/EG, GCTB/geode, NOF, osteoblastoma, metastasis/mieloma, ABC, kista simpel, hiperparatiroid (brown tumor)/hemangioma, infeksi, kondroblastoma/kondromiksoid fibroma | S-01 |
| Litik tidak tegas | LCH, GCTB, osteomielitis, metastasis, mieloma, Ewing, osteosarkoma, kondrosarkoma, leukemia, limfoma | S-01 |
| Campuran | Paget, fibrous dysplasia, osteofibrous dysplasia, adamantinoma, infark awal, metastasis (payudara, paru, prostat) | S-01 |
| Sklerotik fokal | Enostosis, stress fracture, infark lanjut, osteomielitis kronik, osteoma, osteoid osteoma, NOF menyembuh, Paget lanjut, metastasis blastik (prostat, payudara) | S-01 |

### 3.6 Margin — Lodwick–Madewell dan modifikasi

Sistem asli (S-02, pohon keputusan S-03) dan modifikasi Caracciolo (S-08; 183 lesi):

| Grade | Deskripsi | Entitas tipikal | Risiko keganasan (S-08) |
|---|---|---|---|
| IA | Geografik, tepi sklerotik | NOF, abses Brodie, kista simpel, fibrous dysplasia, lipoma intraoseus, kondroblastoma, kondromiksoid fibroma, osteoblastoma | Grade I (IA+IB): ~94% jinak |
| IB | Geografik, tegas tanpa tepi sklerotik | GCTB, enkondroma, ABC; juga kondrosarkoma low-grade, metastasis, mieloma | |
| IC | Geografik, tepi tidak tegas / zona transisi lebar | Kondrosarkoma, osteosarkoma, metastasis, mieloma; GCTB agresif | Grade II (=IC): ~50% ganas |
| II | Moth-eaten | Ewing, limfoma, osteosarkoma, metastasis, osteomielitis | Grade III (II + III + changing margin + occult): ~81% ganas |
| III | Permeatif | Sama dengan grade II | |

Bukti pendukung bobot: margin, keterlibatan korteks, dan pola destruksi adalah tiga
fitur terpenting dalam model random forest 796 pasien (S-09); tepi tidak tegas, zona
transisi lebar, destruksi korteks, dan periosteal maligna adalah empat tanda dengan PPV
tertinggi, dan kehadiran keempatnya memberi yield 100% untuk keganasan/infeksi (S-10).

### 3.7 Korteks dan komponen ekstraoseus

- Endosteal scalloping dan ekspansi (shell) → proses lambat: NOF, fibrous dysplasia, kista simpel/ABC, GCTB, kondromiksoid fibroma; **pengecualian ganas**: kondrosarkoma low-grade, metastasis ginjal/tiroid (S-01).
- Destruksi korteks + massa jaringan lunak → ganas high-grade atau osteomielitis agresif (S-01).
- Massa jaringan lunak besar **tanpa** destruksi korteks nyata → tumor sel bulat kecil (Ewing, limfoma) menembus kanal Havers (S-01). Ini aturan khusus dalam logika skor.

### 3.8 Reaksi periosteal

| Pola | Interpretasi | Entitas | Sumber |
|---|---|---|---|
| Solid / tipis | Non-agresif | Osteoid osteoma, osteomielitis, penyembuhan fraktur | S-01 |
| Shell | Lesi litik ekspansil lambat | GCTB, ABC | S-01 |
| Lamelar (onion-skin) | Agresif, pertumbuhan intermiten | Ewing, osteosarkoma, osteomielitis, kondroblastoma | S-01 |
| Spikulasi hair-on-end / sunburst | Agresif, kontinu | Ewing (hair-on-end), osteosarkoma (sunburst, matriks osteoid menambah densitas) | S-01, S-15 |
| Codman | Terputus, cepat | Osteosarkoma klasik; kadang infeksi, metastasis | S-01 |

Jika beberapa pola hadir sekaligus, agresivitas dinilai dari pola yang paling agresif (S-01).

### 3.9 Matriks

| Matriks | Gambaran | Entitas | Sumber |
|---|---|---|---|
| Osteoid | Fluffy, amorf, cloud-like, padat | Osteoid osteoma, osteoblastoma, osteosarkoma | S-01, S-15 |
| Kondroid | Ring-and-arc, popcorn, flokulen, koma | Enkondroma, kondroblastoma, kondrosarkoma, kondromiksoid fibroma (jarang termineralisasi) | S-01, S-18 |
| Ground-glass | Kabut homogen | Fibrous dysplasia (+3); kadang ossifying fibroma | S-01, S-22 |
| Tidak ada | — | Tidak menyingkirkan tumor pembentuk matriks | S-01 |

### 3.10 Multiplisitas

- **Jinak multifokal**: brown tumor, amiloidosis, CRMO/CNO, fibrous dysplasia poliostotik (McCune-Albright, Mazabraud), HME/osteokondromatosis (risiko transformasi ganas ~10% vs ~1% pada osteokondroma soliter), Ollier/Maffucci, Paget, LCH (20% multifokal) (S-01, S-22, S-23, S-26).
- **Ganas multifokal**: metastasis (>90% poliostotik), mieloma (>90%), leukemia/limfoma; osteosarkoma, Ewing, dan osteomielitis bisa multifokal pada anak (S-01, S-24).

---

## 4. Logika skor dan pemeringkatan (Sumbu B)

### 4.1 Rumus

Untuk setiap entitas `E` dan setiap fitur `f` yang diisi pengguna (bukan `unknown`):

```
skor(E) = base_prior(E) + bobot_usia(E, age_group) + Σ_f bobot(E, f, nilai_f) + Σ aturan_khusus(E, fitur)
```

- `base_prior` (skema v1.1.0, v0.6.0): prior prevalensi per entitas dalam skala yang sama — 0 umum,
  −1 jarang, −2 sangat jarang — relatif terhadap banding lesi tulang fokal (S-01, S-05, S-06).
  Ditampilkan sebagai baris alasan "Prevalensi". Sangat jarang (−2): desmoplastic fibroma, clear cell
  CS, spektrum OFD–adamantinoma, BPOP, kondroma periosteal, osteosarkoma parosteal dan periosteal.
  Jarang (−1): osteosarkoma telangiektatik, kordoma, CMF, limfoma tulang, osteoblastoma, kondroblastoma,
  brown tumor, lipoma intraoseus, Paget (jarang di Asia). TB tulang sengaja 0 (konteks Indonesia).
- `bobot_usia` diambil dari tabel 3.1 (rentang −5 … +3).
- `bobot` dari tabel 3.2–3.10, disimpan per entitas dalam basis pengetahuan JSON.
- **Hard constraint**: bobot −5 menandai kombinasi yang hampir mustahil (mis. GCTB dengan
  fisis terbuka; Ewing pada usia 60+). Entitas dengan ≥1 hard constraint tetap ditampilkan
  di bagian "disingkirkan karena…" agar penalaran transparan — tidak dihapus diam-diam.
- **Aturan khusus** (dikodekan eksplisit, masing-masing dengan sumber), contoh:
  - `soft_tissue_mass=present` **dan** `cortex ∈ {intact, focal_breach}` → +2 untuk Ewing dan limfoma (S-01).
  - `transverse=juxtacortical_surface` **dan** kontinuitas korteks–meduler dilaporkan → +3 osteokondroma (S-01).
  - `density=sclerotic` → `margin_lodwick` diabaikan; banding dipindah ke cabang sklerotik 3.5 (S-01).
  - `clinical_flags` berisi `known_primary_malignancy` dan `age_group ∈ {40-59, 60+}` → +2 metastasis (S-01).

### 4.2 Tampilan hasil

1. **Sumbu A** di atas: "Pola tampak jinak / indeterminate / agresif" berdasarkan margin,
   korteks, periosteal, massa — dengan kalimat "pola agresif tidak sama dengan ganas;
   osteomielitis dan beberapa lesi jinak dapat tampak agresif" (S-01, S-10).
2. **Sumbu B**: minimal 5 entitas teratas, dengan skor dan **daftar alasan per fitur**
   (`fitur → bobot → kode sumber`), diikuti bagian "dipertimbangkan tetapi skor rendah"
   dan "disingkirkan karena hard constraint".
3. **Pertimbangan lanjutan** (bukan rekomendasi klinis individual): fitur mana yang akan
   paling mengubah peringkat jika diketahui (information gain sederhana dari basis bobot) —
   mis. "status fisis belum diisi; ini membedakan GCTB vs kondroblastoma".
4. **Sumber** yang dikutip di layar itu, dengan lisensi dan atribusi.

### 4.2a Operasionalisasi Sumbu A (prototipe v0.3.0)

Poin agresivitas dijumlahkan dari empat fitur (skala 0–9), lalu dibagi tiga kelas:

| Fitur | Nilai → poin |
|---|---|
| `margin_lodwick` | IA 0 · IB 1 · IC 2 · II 3 · III 3 |
| `cortex` | intact / scalloping / expansion 0 · focal_breach 1 · destruction 2 |
| `periosteal` | none / solid / shell 0 · lamellated / spiculated / codman 2 |
| `soft_tissue_mass` | absent 0 · present 2 |

0–1 "tampak non-agresif" · 2–3 "indeterminate" · ≥4 "tampak agresif". Dasar: gradasi
Lodwick–Madewell (S-01, S-08) dan empat tanda dengan PPV tertinggi untuk keganasan/infeksi
(S-10). Fitur yang tidak diisi tidak dihitung; bila keempatnya kosong, sumbu A tidak dinilai.
Ambang ini heuristik untuk tampilan dan akan dikalibrasi bersama bobot.

### 4.3 Kalibrasi awal dan validasi

- Bobot awal ditetapkan dari tabel sumber (expert-rule). Setelah prototipe web jadi,
  bobot diuji terhadap kasus-kasus terpublikasi berlisensi terbuka (mis. gambar/kasus
  CC BY dari Insights into Imaging, Cancers, JCM) dan kasus Radiopaedia dengan atribusi
  CC BY-NC-SA (S-30) — **tanpa menyimpan gambar**, hanya fitur yang dikodekan.
- Reliabilitas antar-pembaca untuk fitur input: kesepakatan hampir sempurna untuk sebagian
  besar fitur, tetapi hanya "substansial" untuk reaksi periosteal, massa ekstraoseus, dan
  scalloping (S-27) — fitur-fitur ini diberi teks bantuan (`help_id`) yang lebih rinci di UI.
- Evidence yang relevan untuk ekspektasi kinerja: pendekatan sistematis radiografi
  menghasilkan sensitivitas tinggi tetapi spesifisitas rendah untuk keganasan (S-10);
  nilai tambah modalitas berurutan setelah radiograf bersifat moderat (S-11).

---

## 5. Daftar entitas awal (v0.1)

Pengelompokan mengikuti struktur klasifikasi WHO edisi ke-5 (2020), dinyatakan ulang
(S-13, S-14, S-28, S-29 — dua yang terakhir cite-only); entitas non-neoplastik ditambahkan
karena wajib ada dalam banding radiologis.

| Kelompok | Entitas |
|---|---|
| Kondrogenik | Osteokondroma; enkondroma; kondroma periosteal; kondroblastoma; kondromiksoid fibroma; atypical cartilaginous tumour / kondrosarkoma grade 1 (ACT di apendikular, CS1 di aksial per WHO 2020); kondrosarkoma grade 2–3; kondrosarkoma dediferensiasi; clear cell; mesenkimal |
| Osteogenik | Osteoma; osteoid osteoma; osteoblastoma; osteosarkoma konvensional; telangiektatik; low-grade central; parosteal; periosteal; high-grade surface |
| Fibrogenik | Desmoplastic fibroma; fibrosarkoma |
| Vaskular | Hemangioma; epithelioid hemangioma; EHE; angiosarkoma |
| Kaya sel raksasa osteoklastik | ABC; NOF (fibroxanthoma); GCTB (intermediate sejak WHO 2020, S-01, S-17) |
| Notokordal | Kordoma |
| Mesenkimal lain | Kista tulang simpel; fibrous dysplasia; osteofibrous dysplasia; adamantinoma; lipoma intraoseus; BPOP (Nora) |
| Hematopoietik | Plasmasitoma/mieloma; limfoma tulang; LCH; Erdheim-Chester |
| Sel bulat kecil tak berdiferensiasi | Ewing sarcoma; CIC-rearranged; BCOR-altered (dicatat sebagai sub-entitas) |
| Non-neoplastik (wajib dalam banding) | Metastasis; osteomielitis/abses Brodie; tuberkulosis tulang; geode/ganglion intraoseus; infark tulang; stress fracture; Paget; brown tumor; enostosis; CRMO |

Setiap entitas akan memiliki satu berkas JSON berisi: nama (EN + ID), kelompok WHO,
kalimat definisi dalam kata sendiri, bobot per fitur, aturan khusus, daftar sumber,
dan catatan "mimics/pitfalls".

---

## 6. Keputusan desain (ditetapkan pemilik proyek, 2026-11-09)

| # | Pertanyaan | Keputusan |
|---|---|---|
| 1 | Bahasa | Nama entitas dalam bahasa Inggris standar WHO (`name_en`) dengan padanan Indonesia (`name_id`); teks penjelasan dan UI dalam bahasa Indonesia, EN opsional |
| 2 | Kelompok usia | **Direvisi 2026-11-09 (v0.3.1):** status lempeng pertumbuhan digabung ke usia. Tujuh nilai: 0–9 · 10–19 fisis terbuka · 10–19 fisis tertutup · 10–19 fisis tidak dapat dinilai · 20–39 · 40–59 · 60+. Fitur `physis` terpisah dihapus. Struktur skema data tidak berubah. |
| 3 | Skala bobot | Skala sederhana −5 / −2 / 0 / +1 / +2 / +3 (bukan likelihood ratio) |
| 4 | Cakupan v1 | Tulang panjang + pelvis + spine (termasuk sakrum). Tangan/kaki, kalvaria, klavikula, kalkaneus tetap ada sebagai nilai `bone_class` tetapi entitasnya dilengkapi di v2 |
| 5 | Sumber cite-only | Boleh dikutip secara bibliografis untuk fakta yang dinyatakan ulang; tidak ada konten yang disalin |

Konsekuensi: draf skema data tidak memerlukan perubahan struktur dan dibekukan sebagai
`schema/kb-schema.json` v1.0.0. Perubahan skema selanjutnya tetap memerlukan persetujuan
eksplisit sebelum dilakukan.

## 7. Konvensi penulisan berkas entitas

- Satu berkas per entitas di `data/entities/<id>.json`, divalidasi oleh `tools/validate_kb.py`.
- Bobot diturunkan dari tabel §3; nilai yang tidak disebut = 0 (tidak ditulis).
- Setiap `feature_weights[fitur][nilai]` dan setiap `rules[]` wajib punya `source_ids`.
- `note_id` adalah alasan satu kalimat yang akan tampil di layar hasil — kata sendiri.
- `pitfalls_id` berisi mimic dan jebakan yang relevan secara radiologis.
- Batch 1 (v0.2.0) berisi entitas inti; tinjauan bobot oleh pemilik/pengajar dilakukan
  sebelum batch berikutnya ditulis dengan gaya yang sama.
