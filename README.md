# Sistem Pemantauan MPB 2026–2035: Perlis

Versi **standalone Perlis**: sebiji seperti sistem Terengganu (`whothea-my/mpb-sistem-terengganu`), tetapi hanya memaparkan Perlis.

- Negeri: Perlis sahaja (kod `PLS`); pejabat wilayah `PLS` (Pejabat MPC Perlis).
- Peta: Perlis satu kawasan (Perlis tiada daerah pentadbiran, dan OpenStreetMap tiada sempadan mukim). Lokasi firma direkod ikut bandar
  (Kangar, Arau, Padang Besar, Kuala Perlis, Chuping dan lain-lain). Sempadan OpenStreetMap (ODbL) diklip dengan daratan Natural Earth;
  sumber dalam `dev/geo-src/`, jana semula dengan `pip install shapely && python3 dev/build-geo.py dev/geo-src`.
- Agensi negeri: MPC Perlis, UPEN Perlis, PKENPS, NCIA, ILP Kangar, MADA, Jabatan Pertanian Perlis, MP Kangar dan UniMAP.
- Data demo (`pilot-data.sql`, dijana oleh `dev/build-pilot.mjs`): 14 inisiatif Perlis rekaan, 19 program, lebih 1,000 firma rekaan. Semua nama orang dan firma adalah rekaan.
- Akaun demo Sekretariat: `sekretariat.pls@demo.mpc.gov.my`.
- Cloudflare: Pages `mpb-sistem-perlis` (https://mpb-sistem-perlis.pages.dev, bersambung ke GitHub: setiap push ke `main` dilancar automatik), D1 `db-perlis`.

Nota asal sistem NRO:

# Sistem Pemantauan MPB 2026–2035: Wilayah Utara (NRO)

Versi untuk Pejabat Wilayah Utara: **Pulau Pinang, Kedah dan Perlis**. Disalin daripada sistem SRO (Johor dan Melaka) dan disesuaikan:

- Daerah dan peta daerah Pulau Pinang (5), Kedah (12) dan Perlis (1 kawasan; Perlis tiada daerah pentadbiran). Sempadan daripada OpenStreetMap (ODbL).
- Agensi negeri utara dalam `data/agencies.csv` (UPEN, InvestPenang, PDC, PSDC, Invest Kedah, PKNK, KTPC, LADA, PKENPs, PBT utama dan NCIA). **Cadangan: nama dan laman perlu disahkan Sekretariat.**
- Data demo (`pilot-data.sql`, dijana oleh `dev/build-pilot.mjs`): 14 inisiatif negeri rekaan (9 Pulau Pinang, 4 Kedah, 1 Perlis), 19 program dan firma rekaan untuk ujian sahaja. Gantikan dengan data sebenar melalui templat dalam `data/templates/`.

Pemantauan teras, agenda dan sub-inisiatif MPB oleh PM dan APM. Log masuk dengan akaun Microsoft agensi, kemudian papan pemantauan: angka utama, kemajuan mengikut teras dan daftar "Struktur pelan dan pemiliknya".

- **Platform:** Cloudflare Pages (folder `public/`) + Pages Functions (`functions/`, kod dalam `lib/`) + D1 (SQLite).
- **Log masuk:** Microsoft Entra ID (OIDC). Hanya pegawai yang dijemput.
- **E-mel:** Microsoft Graph `sendMail`. Peringatan automatik melalui Worker berjadual (`cron-worker.js`).

| Folder / fail | Kandungan |
|---|---|
| `public/` | Antara muka (HTML, CSS, JS tanpa kerangka) |
| `functions/` | Laluan `/api/*` dan `/auth/*` |
| `lib/` | API, log masuk, e-mel, pengiraan dan kebenaran |
| `schema.sql`, `seed.sql` | Skema D1 dan struktur 3 teras, 15 agenda, sub-inisiatif dan inisiatif negeri |
| `seed-data.sql`, `data/` | Agensi, agensi peneraju, 142 KPI SMART dan sasaran 2026–2035 (dijana daripada CSV); templat import pegawai, program dan firma |
| `cron-worker.js` | Worker berjadual untuk peringatan harian |
| `dev/` | Ujian tempatan sahaja (`node dev/server.mjs`, port 8788) |

Panduan persediaan penuh: [README-SETUP.md](README-SETUP.md).

Ujian tempatan: `node dev/server.mjs` dari folder ini, buka `http://localhost:8788`. Data ujian disimpan dalam browser sahaja. `node dev/build-demo.mjs` menjana demo satu fail `dev/mpb-demo.html`.
