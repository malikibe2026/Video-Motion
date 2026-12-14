# Gaya Blotato: tech, newsprint, glass (9:16)

Carta D3 daripada [Blotato ContentSkills](https://github.com/blotato/contentskills) (lesen MIT, Hak Cipta (c) 2026 Blotato),
dipasang pada pentas menegak 1080x1920 dengan data rekaan dalam Bahasa Malaysia.
Sumber: commit `003a60a`, iaitu commit yang sama dengan submodule `contentskills` dalam Video-Motion-3.

![Pratonton: satu baris bagi setiap tema (tech, newsprint, glass)](pratonton.png)

| Tema | Rupa | Carta disalin | Dalam video |
|---|---|---|---|
| `tech` | Kad kaca gelap, tajuk Montserrat tebal bercahaya, aksen biru | bar-chart, line-chart, donut, big-number, ranking, versus, timeline, level-columns, percent-strips, mosaic-stat | 6 adegan, 44 s |
| `newsprint` | Kertas putih pudar, dakwat hitam, satu kata kunci serif italik merah, objek seperti tiket dan resit | bar-chart, line-chart, donut, big-number, ranking, versus, table, timeline, steps, slope, bar-race | 7 adegan, 38.5 s |
| `glass` | Panel kaca putih di atas latar biru gelap, garis halus, angka nipis, satu titik aksen | bar-chart, line-chart, donut, dot-grid, range, steps, timeline, calendar, versus, ranking, slope, measure | 7 adegan, 40.5 s |

Carta `glass` ialah carta tema `fashion` Blotato yang dilukis dengan kit `glass`. Ini cara Blotato sendiri melakukannya (`"extends": "fashion"` dalam `theme.json`).
Carta yang khusus untuk suntingan video (cut-strip, edit-pulse, pause-bars, reel-stats dan sebagainya) tidak disalin.

## Fail

| Fail | Guna |
|---|---|
| `adegan.json` | Tajuk, data rekaan dan senarai adegan bagi setiap tema. Ubah fail ini untuk data sebenar |
| `pentas.html` | Pentas 1080x1920: tajuk atas, kad carta 1080x1080 di tengah, jalur kemajuan dan nota sumber di bawah |
| `render.mjs` | Pelayan statik, semakan data, render bingkai demi bingkai melalui Playwright, kemudian ffmpeg |
| `library/` | Fail Blotato (kit, carta, fon, D3) dengan struktur folder asal, supaya import `/library/...` berfungsi tanpa ubah suai |
| `pratonton.png` | Carta bar, garis dan ranking bagi setiap tema (satu baris bagi setiap tema) |

## Render

Perlu Node 18+, Playwright (Chromium) dan ffmpeg.

```bash
cd video/gaya-blotato
node render.mjs                 # semua tema, 30 fps -> out/tech.mp4, out/newsprint.mp4, out/glass.mp4
node render.mjs glass 15        # satu tema, draf 15 fps
node render.mjs --pegun         # bingkai pegun setiap adegan sahaja (semakan pantas)
node render.mjs --lihat         # buka pelayan dan pratonton dalam pelayar
```

Render penuh mengambil masa kira-kira 10 hingga 12 minit bagi setiap tema (diukur di persekitaran cloud tanpa GPU). `out/` juga mengandungi:
- `semakan-data.md`: setiap angka yang dipaparkan dan hasil semakan
- satu PNG bagi setiap adegan

## Semakan data

Sebelum merender, `render.mjs` menyemak `adegan.json`. Jika ada yang tidak sepadan, ia berhenti dan tiada video dihasilkan.

- Jumlah borang mingguan mesti sama dengan nombor besar (8,642).
- Kadar respons kumulatif mesti sama dengan jumlah kumulatif ÷ sasaran × 100 (1 titik perpuluhan).
- Peratus kaedah respons mesti berjumlah 100.

Semakan ini khusus untuk cerita contoh. Jika anda tukar cerita, kemas kini fungsi `semakData()` juga.

## Ubah suai yang dibuat pada fail Blotato

Semua fail di bawah `library/` disalin tanpa ubah, kecuali yang berikut. Setiap satu ada nota `Diubah suai` di bahagian atas fail.

- `themes/tech/d3/pieces/line-chart.js`: prop pilihan `suffix` (cth `%`) pada nombor besar.
- `themes/newsprint/d3/pieces/line-chart.js`: prop pilihan `since` menggantikan teks Inggeris "since ..." dalam notifikasi. Prop `deltaSuffix` membolehkan beza peratus ditulis tanpa `%`, kerana nilainya ialah **mata peratus**, bukan peratus.
- `themes/*/fonts/catalog.json`: dipangkas kepada fon yang digunakan oleh carta sahaja.

Pentas (`pentas.html`) mengubah dua perkara, kedua-duanya tanpa menyentuh fail Blotato:
- `tech`: latar segi empat kad dan cahaya bucunya dipindah ke seluruh bingkai, supaya tiada tepi segi empat kelihatan.
- `glass`: kad dikecilkan ke 960 px supaya ada jidar sisi.

## Lesen

- Kod Blotato: MIT. Teks penuh ada dalam `library/LICENSE`. Kekalkan fail ini jika menyalin `library/`.
- D3 7.9.2: ISC (`library/_shared/vendor/D3-LICENSE`).
- Fon (Montserrat, Inter Tight, Space Mono, Archivo Black, Anton, Instrument Serif, Hanken Grotesk, DM Mono): SIL OFL 1.1. Lesen setiap fon ada di sebelah fail fon.
- GSAP, three.js, lottie dan gambar contoh Blotato **tidak** disalin. Gambar `presenter-*.jpg` ialah wajah pengarang Blotato dan tiada carta di sini yang menggunakannya.

## Had dan risiko

- **Data rekaan sahaja.** Setiap bingkai tertulis "Data rekaan". Buang label itu hanya selepas data sebenar dimasukkan dan disemak.
- **Nombor besar diringkaskan.** Dalam `tech`, nilai 10,000 ke atas ditulis sebagai `12.4K` dan nilai sejuta ke atas sebagai `2.4M` (singkatan Inggeris). Untuk angka besar, ubah unit (cth "ribu") atau guna tema lain.
- **Pemisah ribu dan titik perpuluhan** ikut format `en-US` (1,234.5). Format ini sama dengan amalan biasa di Malaysia.
- **Panjang teks.** Tajuk dikecilkan secara automatik. Label unit `glass` pula boleh terpotong jika melebihi kira-kira 25 aksara.
- Tiada suara latar atau muzik. Video ini ialah contoh gaya, bukan video akhir.
