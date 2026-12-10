# Adendum brief — set konfirmasi v3 (proporsi prevalensi)

Ikuti `docs/validation-brief.md` sepenuhnya, termasuk kosakata fitur terbaru di `data/features.json` (versi 1.3.0).
Ringkasan nilai yang ditambahkan sejak brief awal:
- `transverse`: `juxtacortical_continuous` (lesi permukaan dengan kontinuitas korteks–meduler ke tulang induk).
- `cortex`: `saucerization` (erosi cekung permukaan luar korteks oleh lesi permukaan).
- `periosteal`: `present_unspecified` (reaksi periosteal disebut ada, pola tidak dideskripsikan).
- `matrix`: `coarse_trabeculae` (trabekula vertikal kasar / corduroy / honeycomb).

Aturan khusus v3:
1. **Kasus baru.** Jangan gunakan PMCID berikut (set v1 + v2):
   PMC10053398, PMC10061010, PMC10092402, PMC10182580, PMC10211411, PMC10308969, PMC10507659, PMC10566828, PMC10591400, PMC10666193, PMC10731395, PMC10772315, PMC10784761, PMC10800741, PMC10823460, PMC10898689, PMC10979669, PMC11009832, PMC11090471, PMC11152733, PMC11258625, PMC11327685, PMC11337752, PMC11410064, PMC11414723, PMC11752428, PMC11795071, PMC11913065, PMC11981486, PMC12064254, PMC12159614, PMC12237495, PMC12276759, PMC12281037, PMC12282707, PMC12301156, PMC12328947, PMC12422696, PMC12447880, PMC12510056, PMC12538720, PMC12665491, PMC12867924, PMC13009780, PMC13088670, PMC13162038, PMC13183785, PMC13242908, PMC13248598, PMC13256405, PMC13348370, PMC13375255, PMC13470397, PMC13473768, PMC13499594, PMC13518103, PMC13552019, PMC13552074, PMC13552081, PMC13552156, PMC13552172, PMC13652368, PMC13653146, PMC13674681, PMC13696070, PMC2570438, PMC2769378, PMC2776581, PMC3529877, PMC3785337, PMC3857978, PMC3978408, PMC4251843, PMC4274911, PMC4474449, PMC4719351, PMC4895955, PMC4900123, PMC4984831, PMC5088736, PMC6016128, PMC6159157, PMC6231114, PMC6336584, PMC6351107, PMC6688143, PMC6710840, PMC6794550, PMC6994264, PMC7008654, PMC7371598, PMC7933631, PMC8127800, PMC8147899, PMC8180324, PMC8422016, PMC8719253, PMC8756681, PMC8870413, PMC8930305, PMC9009463, PMC9499060, PMC9510032, PMC9744418, PMC9831237
2. **Aturan pemilihan kuasi-berturut-turut** (mengurangi bias pilih): urutkan hasil pencarian PubMed dari **terbaru**
   (sort by publication date), lalu ambil **kasus pertama yang memenuhi kriteria kelayakan**. Jangan memilih
   berdasarkan tipikal/atipikal; tetap catat `typicality` dengan jujur. Catat di `notes` berapa kandidat yang dilewati dan alasannya.
3. **Teks yang saling bertentangan** (mis. abstrak vs badan teks) untuk satu fitur: **jangan kodekan** fitur itu; catat di `notes`.
4. Dilarang membaca `data/entities`, `tools`, atau `data/validation` (kecuali menulis berkas keluaran Anda).
5. case_id berawalan `V3-` sesuai penugasan. Bila tidak ada kasus yang layak, laporkan; jangan mengganti dengan entitas lain.
6. Keluaran ke `/home/claude/data/validation/raw_v3/<grup>.json`.
