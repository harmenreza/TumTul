# Serah terima sesi UI — 2026-11-19 (diperbarui 2026-12-12)

Dokumen ini untuk memulai sesi baru tanpa kehilangan konteks. Baca bersama `claude/README.md` dan `claude/CHANGELOG.md`.

## Keadaan sekarang

- Prototipe TumTul: https://claude.ai/artifact/DsM6XAJos65GTAABAw79AX (versi 27, diterbitkan 2026-12-23). KB 0.6.4
  (hanya sumber; bobot, prior dan aturan sama dengan 0.6.0), skema data v1.2.0, 37 entitas. Untuk pekerjaan skor dan
  sumber, baca `docs/HANDOFF-SKORING.md`.
- Tema "Negatoskop" (terang/gelap/sistem).
- Nama entitas dan bahasa (2026-12-24, KB 0.6.5, hanya kata-kata): nama entitas hanya dalam Bahasa Inggris (`name_en`);
  `name_id` tetap ada di data karena diwajibkan skema, tetapi tidak ditampilkan. Di dalam teks Indonesia (definisi,
  jebakan, catatan bobot, teks bantuan, keterangan gambar) nama diagnosis ditulis dengan nama WHO berbahasa Inggris,
  dan kalimatnya mengikuti ragam makalah ilmiah Indonesia. Aturan gaya ada di README bagian "Entity names and
  wording"; ikuti aturan itu untuk teks baru. Bobot, prior, aturan, sumber dan skema tidak berubah.
- Ditambahkan di versi 21–24 (2026-12-05, pull request #4, digabung ke `main` 2026-12-12; hanya tampilan, KB, bobot,
  skor dan skema tidak berubah):
  - versi 21: tata letak desktop dua kolom (≥ 1024 px), kode kasus dan tautan "Bagikan" (`#<kode>`), perbaikan baris
    Sumbu B yang tidak bisa dilipat, daftar Sumbu B kosong sebelum ada fitur diisi, pemberitahuan saat nilai
    bergantung dihapus, fokus papan tetap di dalam lembar, satu sumber string versi (`KB_VERSION`, `tools/kbversion.py`);
  - versi 22: lembar "Bandingkan entitas" (dua atau tiga entitas, bobot per baris isian);
  - versi 23: mode "Latihan" (gambar contoh dengan entitas disembunyikan, tanpa penilaian per fitur);
  - versi 24: sakelar istilah ID / EN untuk label fitur dan nilai.
  Rincian dan hasil uji ada di `CHANGELOG.md`.
- Galeri contoh gambar di Sumbu B: 79 gambar disetujui, semua 37 entitas punya gambar (`data/images.json` v0.4.0),
  setelah tinjauan kualitas 23 Des 2026 (`tools/image_review_2026_12.json`, `..._12b.json`, `..._12c.json`). Prototipe
  publik versi 27 (23 Des 2026) memuat 79 gambar ini; antarmukanya sama dengan versi 24. Dua pengecualian atas
  persetujuan pemilik: hemangioma vertebra memakai CT; kondrosarkoma sel jernih memakai radiograf dan CT dari kasus
  dua lesi sinkron.
- Ringkasan "Deskripsi temuan" bergaya ekspertise sudah diterapkan (2026-11-19).
- Elemen visual orisinal yang sudah diterapkan (2026-11-19): lembar "Lokasi lesi" (diagram tulang potongan memanjang
  dan melintang) dan piktogram pada pilihan margin Lodwick, reaksi periosteal, matriks.
- Mockup desain: https://claude.ai/artifact/TtqriTDXt8ourmMVCYXgFN.
- Lembar tinjauan gambar: https://claude.ai/artifact/QJaFQ1VKudCtcoUHGa1Mi2.
- Mockup layar isian dengan gambar tulang skematis (2026-12-05, eksplorasi saja): `design/mockup_input.html`,
  https://claude.ai/artifact/6BeCGsQBrdJVTmWjVVa8NU. Belum diputuskan apakah dipakai.
- Enam konsep tampilan (A1, A2, B1–B4, 2026-12-10) di kanvas "TumTul UI concept explorations"
  (https://claude.ai/artifact/U3p3ZUQuwc9dPekPtaKRN5), menunggu pilihan pemilik. Catatan: B3 tumpang tindih dengan
  "Bandingkan entitas" yang sudah ada di versi 22, dan B4 mirip mode "Latihan" di versi 23.

## Langkah berikutnya (urutan yang disepakati)

1. ~~Ringkasan bergaya ekspertise (ide no. 5)~~ — **selesai 2026-11-19**: strip "Deskripsi temuan" (varian B, terlipat
   dua baris, dibuka dengan ketukan) di atas hasil Sumbu A dan B, dengan tombol Salin. Kamus frasa: `EK`, `EK_NEG`,
   `EK_AGE`, `EK_CLIN`; perangkai: `ekspertise()`; tampilan: `paintEksp()` di `web/template.html`.
2. **Sumbu B sebagai lembar film** (ide no. 3): skor sebagai strip densitas (step-wedge), entitas seri diikat satu kurung.
   **Mockup sudah dibuat 2026-11-19** di kanvas mockup (baris ketiga, artboard 8–11), memakai peringkat asli KB.
   Prototipe belum diubah. Menunggu tiga keputusan pemilik: (a) varian A (panel ikut tema) atau B (seluruh panel
   menjadi lembar film gelap, disarankan); (b) strip relatif terhadap skor teratas atau absolut (mis. 1 anak tangga =
   3 poin); (c) takik dan tulisan tepi film di varian B dipertahankan atau dibuang.
3. Sumbu A sebagai skala bertanda 0–9 (ide no. 4).
4. Polesan: detail negatoskop, logo/ikon aplikasi, suara teks ruang baca (ide no. 6–8).

Semua langkah di atas hanya tampilan; skema data, bobot dan kode fitur tidak berubah.

## Arah desain orisinal (usulan 2026-11-28, belum disetujui)

Pemilik meminta tampilan yang benar-benar orisinal, bukan tampilan generik. Usulan yang diberikan (belum ada yang
diterapkan, belum ada mockup):

1. Lembar film sebagai tata letak hasil (memperluas langkah 2): blok identitas di sudut berisi versi KB, bukan data pasien.
2. Tulang sebagai layar input: satu gambar tulang panjang dengan garis penunjuk ke fitur, pilihan lewat piktogram.
3. Tanpa warna merek: putih kebiruan negatoskop dan dasar film biru-hitam; satu-satunya warna adalah pensil lilin
   (lingkaran, centang, garis bawah), tidak pernah sebagai tombol berisi.
4. Ganti tipografi: satu huruf grotesk sempit dengan angka tabular; huruf mesin ketik hanya di strip "Deskripsi temuan".
5. Piktogram digambar tangan oleh pemilik (Codman, cangkang, margin Lodwick), dipindai dan divektorkan; juga memperkuat HAKI.
6. Satu gerak khas saja: lampu negatoskop berkedip menyala saat hasil muncul.

Pendukung yang diusulkan: foto negatoskop, amplop film dan formulir ekspertise lama dari pemilik sebagai acuan warna
dan proporsi; dan berkas aturan `docs/DESAIN.md` berisi larangan (krem, karat, judul serif, kartu seragam, label
eyebrow). Pertanyaan terbuka ke pemilik: buat mockup layar Fitur dan Sumbu B dengan gaya ini di samping versi sekarang?
Semua ini hanya tampilan; skema data, bobot dan kode fitur tidak berubah.

## Keputusan pemilik yang masih terbuka

- Piktogram: pemilik diminta menilai Codman, cangkang, dan beda IC dengan II; gambar ulang bila kurang tepat.
- Semua entitas sudah punya gambar (23 Des 2026). Aturan gambar tetap: hanya CC0, domain publik, CC BY, CC BY-SA.

## Aturan tetap

- Alat referensi/edukasi, bukan alat diagnostik; tidak pernah satu diagnosis; alasan dan sumber selalu tampil.
- Tidak menganalisis gambar, tidak menyimpan data pasien.
- Tanya pemilik sebelum mengubah skema data. `data/images.json` adalah registri terpisah dari skema KB.
- Gambar contoh: radiograf pra-terapi, kasus paling tipikal (tolak sumber yang menyebut atipikal, tidak lazim,
  lokasi jarang, agresif, raksasa, multifokal, peniru, salah diagnosis), dipotong ke panel radiograf, sisi terpanjang
  ≥ 500 px setelah dipotong, disetujui pemilik satu per satu.
- README, LICENSES, CHANGELOG diperbarui setiap perubahan.

## Cara bekerja di sesi baru

- Sumber kebenaran berkas: repo GitHub publik `harmenreza/TumTul`, cabang `main` (teks + gambar `web/img/`).
  Folder kandidat dan berkas resolusi penuh (`candidates/`, `candidates_pmc/`, `hires/`, `pool_sizes/`) sejak
  2026-12-13 hanya ada di cabang `arsip/gambar-kandidat`. Sejak 2026-12-12 project TumTul hanya memegang status dan tautan;
  salinan berkas di project lama tidak lagi diperbarui. Ruang kerja sesi bersifat sementara: klon repo, jangan mengandalkan
  berkas lokal sesi lama.
- Build: `python3 tools/build_web.py` menyisipkan KB dan `data/images.json` ke `web/template.html` → `web/index.html`.
  Berkas KB (`data/features.json`, `data/sources.json`, `data/entities/*.json`) ada di repo; bila hilang, pulihkan dari
  blok `<script id="kb">` di `web/index.html`.
- Terbitkan ulang prototipe ke URL artifact yang sama; gambar dikirim lewat peta `files` dengan `root` = `web`
  (berkas yang tidak dikirim tetap ada).
- Ruang kerja tidak dapat menjangkau Wikimedia, Europe PMC atau Radiopaedia; pengambilan gambar dijalankan lewat
  GitHub Actions di repo (`fetch-commons.yml`, `fetch-pmc.yml` dengan input `gap`, `fetch-hires.yml`,
  `measure-pool.yml`). Sejak 2026-12-13 semuanya hanya dijalankan manual dari cabang `arsip/gambar-kandidat`
  (pemicu otomatis saat push dihapus; di `main` alur kerja menolak berjalan). Lalu jalankan
  `tools/assemble_images.py` dari `main` dengan checkout cabang arsip sebagai argumen `repo`.
- `tools/assemble_images.py` menulis status yang sama untuk semua rekaman; setelah menjalankannya, tandai kembali
  gambar yang sudah disetujui sebagai `approved`.
- Uji tanpa kepala (Playwright, lebar 400 px, terang dan gelap) sebelum menerbitkan.
- Kode UI terkait: `PICTO`, `pic()`, `choose()`, `mapHTML()`, `openMap()`, `openSheet()` di `web/template.html`.

## Kalimat pembuka yang disarankan untuk sesi baru

> Lanjutkan TumTul dari `docs/HANDOFF-UI.md`. Untuk langkah no. 2 (Sumbu B sebagai lembar film) keputusan saya
> atas mockup adalah: varian …, strip …, takik … .
