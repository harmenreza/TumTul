# Adendum brief — set konfirmasi v2

Ikuti `docs/validation-brief.md` sepenuhnya. Tambahan untuk v2:

- **Tujuan v2:** uji konfirmasi. Kasus harus **baru** — jangan gunakan artikel dengan PMCID berikut (set v1):
  PMC10061010, PMC10211411, PMC10772315, PMC10784761, PMC11009832, PMC11410064, PMC11795071, PMC11913065, PMC12064254, PMC12159614, PMC12301156, PMC12538720, PMC12867924, PMC13162038, PMC13183785, PMC13242908, PMC13473768, PMC13552081, PMC13653146, PMC13674681, PMC4251843, PMC4274911, PMC4474449, PMC6336584, PMC6688143, PMC6994264, PMC7933631, PMC8147899, PMC9009463, PMC9510032, PMC9744418
- **Dua kasus per entitas** yang ditugaskan; usahakan dua kasus itu berbeda lokasi atau kelompok usia agar tidak redundan.
- Pilih kasus yang **se-tipikal mungkin** bila ada pilihan (laporan kasus cenderung atipikal; bila dua kandidat sama baiknya, pilih yang presentasinya lebih klasik). Tetap tandai `typicality`.
- case_id memakai awalan `V2-` dan nomor yang ditentukan dalam penugasan.
- Kosakata fitur kini memiliki tiga nilai tambahan (features 1.2.0):
  - `transverse`: `juxtacortical_continuous` — lesi permukaan dengan kontinuitas korteks dan meduler ke tulang induk (ciri osteokondroma); `juxtacortical_surface` untuk lesi permukaan tanpa kontinuitas.
  - `cortex`: `saucerization` — erosi cekung permukaan luar korteks oleh lesi permukaan (bukan scalloping endosteal).
  - `periosteal`: `present_unspecified` — reaksi periosteal disebut ada tetapi polanya tidak dideskripsikan.
- Seperti sebelumnya: jangan membaca `data/entities` atau `tools`; kodekan hanya dari teks; setiap fitur wajib punya kutipan bukti.
