# Proposal Penelitian — Validasi Kasus Praktik TumTul (Studi VALID-TumTul)

**Status:** Draf 0.1 · **Tanggal:** 2026-11-10 · **KB yang diuji:** v0.6.0 (dibekukan sebelum kasus pertama dibaca)
**Naskah lengkap:** dokumen Claude Docs — https://claude.ai/artifact/TGKRyBf3viaYsbkgaXyN91
**Besar sampel:** `tools/sample_size_p1.py` (benih 20261110)

Berkas ini adalah ringkasan dan penunjuk. Naskah lengkap (Bab I–VI, daftar pustaka, lampiran) ada di dokumen di atas.
Proposal ini menjalankan butir peta jalan "validasi kasus praktik" setelah set literatur v1–v4.

## 1. Rancangan

| | Tahap 1 — uji diagnostik | Tahap 2 — studi pembaca |
|---|---|---|
| Desain | Potong lintang retrospektif, satu pusat | Silang berpasangan, multi-reader multi-case |
| Kasus | 200 kasus berturut-turut, histopatologi, tulang panjang/pelvis/vertebra, radiograf pra-terapi | 80 kasus acak berstrata dari 200 kasus Tahap 1 |
| Pembaca | 2 radiolog MSK (bukan penyusun bobot), terpisah, buta diagnosis; fitur konsensus | 6 residen + 6 radiolog umum; dua sesi berjeda ≥ 4 minggu |
| Uji indeks | Daftar banding TumTul atas fitur konsensus, KB beku | Banding pembaca (≤ 3) dengan vs tanpa TumTul |
| Titik akhir primer | Top-3 TumTul; H0 ≤ 65%, H1 = 75%, binomial eksak satu sisi α 0,025 | Selisih Top-3 pembaca; ANOVA Obuchowski–Rockette, α 0,05 dua sisi |
| Besar sampel | n = 200 → power 85,5%; tolak H0 bila ≥ 144 benar | 12 × 80 → power 95,1% (dasar) / 89,4% (variabilitas besar) untuk selisih 10 poin |

Sekunder: Top-1/Top-5, per kelompok WHO dan perilaku, Sumbu A terhadap keganasan, tangkapan keganasan, perubahan
jawaban merugikan/menguntungkan (bias otomasi), keyakinan, waktu baca, kappa/AC1 per fitur, System Usability Scale.
Pelaporan: STARD 2015, butir DECIDE-AI yang relevan, GRRAS. Praregistrasi sebelum pembacaan.

## 2. Keputusan yang menunggu pemilik (belum ada yang diterapkan)

1. Versi yang dibekukan: v0.6.0 apa adanya, atau v0.7 bila hipotesis v0.7 diterapkan lebih dulu.
2. Populasi primer: semua kasus layak dalam cakupan anatomi v1; diagnosis di luar 37 entitas dihitung gagal.
3. Aturan seri untuk titik akhir primer: peringkat konservatif (jumlah entitas dengan skor ≥ skor entitas rujukan).
   Berbeda dari konvensi v1–v4 (posisi dalam daftar terurut); peringkat seperti tampilan dilaporkan sebagai sensitivitas.
4. Formulir Kasus Praktik untuk Tahap 2: penanda sesi/kondisi dan cap waktu mulai — **perubahan kamus data formulir**,
   bukan skema KB; tidak dilakukan tanpa persetujuan.
5. Tempat penyimpanan data penelitian: basis data artifact (awan pihak ketiga) atau server institusi; wajib dinyatakan ke komite etik.
6. Dua pembaca ahli di luar tim pengembang; pemilik menjadi koordinator, bukan pembaca.
7. Pembanding Tahap 2 tanpa rujukan lain; radiograf saja pada analisis primer.
8. Periode kasus (diasumsikan 2021–2025), kelayakan 200 kasus dari register patologi, sumber dana dan satuan biaya.

## 3. Asumsi yang bukan data

- Tahap 1: batas kinerja 65% dan perkiraan 75% adalah penilaian peneliti (pembanding: Top-3 60% untuk 29 diagnosis pada
  model naive Bayes Do dkk. 2017; Top-3 69% TumTul pada input miskin, set v4).
- Tahap 2: Top-3 pembaca tanpa bantuan 55% dan semua komponen varians adalah asumsi; diperiksa ulang dengan data Tahap 1
  sebelum Tahap 2 dimulai.
