# Video dakwah: Menjaga Lisan

Video 60 saat, 9:16 (1080x1920, 30 fps), tanpa audio. Gaya **Newsprint** daripada Blotato ContentSkills
(`video/gaya-blotato`): kertas hangat, dakwat hitam, satu merah isyarat, kad putih, cop getah merah.
Konsep: **"Setiap kata direkod"**. Ayat Qaf 50:18 sendiri tentang malaikat yang merekod, jadi resit,
jam `REC` dan cop menjadi bahasa visual sepanjang video.

| Masa    | Adegan          | Isi                                                          |
| ------- | --------------- | ------------------------------------------------------------ |
| 0–7 s   | `01-rekod`      | Resit: purata 16,000 kata sehari, cop DIREKOD                |
| 7–20 s  | `02-ayat`       | Surah Qaf 50:18 (Uthmani) dan terjemahan Basmeih             |
| 20–33 s | `03-hadis`      | Petikan Sahih al-Bukhari 6018: berkata baik atau diam        |
| 33–44 s | `04-semak`      | Nasihat: Benarkah? Baikkah? Perlukah? Cop LULUS              |
| 44–53 s | `05-ganti`      | Amalan: suis daripada buruk kepada baik                      |
| 53–60 s | `06-tutup`      | Resit penutup: "Biar yang baik direkod", cop JAGA LISAN      |

## Ubah teks

Semua teks ada dalam **`teks.js`**. Adegan membaca fail itu ketika dimuatkan, jadi tiada HTML perlu disentuh.

- `*perkataan*`: kata kunci (merah serif condong dalam tajuk; tebal bergaris penanda dalam teks biasa).
- `(kurungan)`: tambahan penterjemah, dipaparkan kelabu.
- Teks yang lebih panjang mungkin perlu masa adegan yang lebih panjang (`video.json`) atau saiz fon yang lebih kecil.

## Render

```
export MOTION_VIDEO_CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome   # bekas awan ini sahaja
cd video/dakwah-lisan
node ../../.claude/skills/motion-video/scripts/video.mjs check            # semakan saiz teks, masa baca, kontras
node ../../.claude/skills/motion-video/scripts/video.mjs render --draft   # draf separuh saiz
node ../../.claude/skills/motion-video/scripts/video.mjs render           # akhir: out/dakwah-lisan.mp4
```

## Sumber

| Teks                         | Sumber                                                                                               |
| ---------------------------- | ---------------------------------------------------------------------------------------------------- |
| Qaf 50:18, Arab              | fawazahmed0/quran-api, edisi `ara-quranuthmanihaf` (Uthmani Hafs)                                    |
| Qaf 50:18, makna             | fawazahmed0/quran-api, edisi `msa-abdullahmuhamma` (Abdullah Muhammad Basmeih, Tafsir Pimpinan Ar-Rahman) |
| Bukhari 6018, Arab           | fawazahmed0/hadith-api, edisi `ara-bukhari`, hadis 6018 (Kitab al-Adab), daripada Abu Hurairah       |
| Bukhari 6018, makna BM       | **Terjemahan sendiri**, berpandukan edisi `eng-bukhari` dan `ind-bukhari` (tiada edisi Melayu)        |
| 16,000 kata sehari           | Mehl et al. (2007), *Are Women Really More Talkative Than Men?*, Science 317(5834): 82               |
| Nasihat dan amalan (adegan 4–5) | Kata-kata nasihat umum, bukan teks hadis; dilabel "Nasihat" dan "Amalan"                          |

## Semak sebelum siar

1. **Teks Arab ayat dan hadis**: bandingkan dengan mushaf dan kitab hadis yang muktabar, termasuk baris.
2. **Terjemahan hadis**: terjemahan BM itu saya tulis sendiri. Minta ustaz atau rujuk terjemahan rasmi.
3. **Angka 16,000**: daripada kajian 2007 (396 peserta, 6 sampel di AS dan Mexico). Kajian Universiti Arizona
   kemudian melaporkan purata menurun ke sekitar 13,000. Jika mahu lebih selamat, tukar kepada "beribu-ribu kata".
4. Ayat 50:18 dimulakan dengan `مَّا` bersyaddah seperti dalam teks Uthmani sumber (sambungan bacaan dari ayat 17).

## Lesen

- Gaya dan fon Newsprint: Blotato ContentSkills (MIT), fon Hanken Grotesk, Instrument Serif, DM Mono (OFL).
- Amiri dan Amiri Quran (OFL), dimuat turun melalui Fontsource.
- Ikon Lucide (ISC), `icons.LICENSE.txt`.
