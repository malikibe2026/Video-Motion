# Video dakwah: Di Pintu-Nya (ringkasan ceramah)

Ringkasan ceramah **"Jangan Gelisah, Sedih, Kecil Hati! Kalau Tak Diberi Oleh Allah"** oleh Habib Ali Zaenal Abidin
Al-Hamid (Qamarun Channel, 3 Nov 2024, https://youtu.be/dhb4y8p2POY). Ringkasan penuh bertulis ada dalam
**`ringkasan.md`**.

- **Format:** 114.5 saat, 9:16 (1080x1920, 30 fps), dengan suara bacaan sari kata (`audio/suara-sari-kata.wav`,
  dibekalkan pengguna). Babak dan sari kata mengikut masa suara.
- **Sari kata:** dibakar dalam video, perkataan aktif atas pil merah. Juga fail berasingan: `out/subtitles.srt` dan `out/subtitles.vtt`.
- **Konsep "Pintu":** datang daripada kata penceramah, *berdiri di pintu Allah*. Satu gerbang runcing bergaris dakwat
  membuka dan menutup video. Setiap bab ialah "bilik" dalam gaya repo yang berbeza, tetapi palet, jenis huruf,
  kepala dan sari kata kekal sama.

| Masa      | Adegan           | Gaya (sumber dalam repo)                         | Isi                                                     |
| --------- | ---------------- | ------------------------------------------------ | ------------------------------------------------------- |
| 0–7 s     | `01-pintu`       | Blotato Newsprint (`video/gaya-blotato`)         | Pintu renggang: "Tak diberi pun satu pemberian."        |
| 7–22 s    | `02-ujian`       | Blotato Newsprint                                | Nikmat dan musibah dicop UJIAN; Al-'Ankabut 29:2        |
| 22–38 s   | `03-adab`        | Manim (`video/gaya-manim`): tulis dan ubah kapur | Mudah berdoa, sukar bertahan; perintah → rayuan         |
| 38–53 s   | `04-analogi`     | Blotato Glass                                    | Anak 6 tahun minta Mercedes; hikmah memberi dan menahan |
| 53–72 s   | `05-sejarah`     | Blotato Tech / garis cahaya                      | Nabi Ibrahim (2:129) → Nabi Muhammad SAW; Nabi Zakaria  |
| 72–91 s   | `06-hudaibiyah`  | Newsprint + carta (`video/statistik-ujian`)      | Laluan dihalang; Al-Fath 48:1; 19 tahun berbanding 2    |
| 91–104 s  | `07-hikmah`      | Blotato Newsprint                                | Hadis *qadarullah*; helai ZAHIR diselak, HIKMAH terdedah |
| 104–115 s | `08-tutup`       | Blotato Newsprint                                | Pintu terbuka luas; "Tetap di pintu-Nya."; kredit       |

## Ubah teks dan suara

- **Teks pada skrin:** `teks.js`. `*perkataan*` jadi kata kunci merah serif condong dalam tajuk.
- **Suara:** `audio/suara-sari-kata.wav` bermula 0.4 s selepas awal video (`voiceover` dalam `video.json`).
  `audio/suara-sari-kata.srt` ialah skripnya: setiap baris dengan masa ia dituturkan dalam fail suara (jam fail).
  Masa itu memastikan setiap perkataan jatuh dalam barisnya.
- **Sari kata:** `sarikata.json`, teks setiap kiu mengikut susunan suara. Perkataannya mesti sama dengan suara. Kiu yang
  Whisper salah dengar boleh diberi `"masa"` (saat fail suara, satu pasang setiap perkataan).
- **Babak ikut suara:** `chapters.json` menamakan perkataan pertama setiap babak. `tools/timeline.mjs` menetapkan
  panjang babak dalam `video.json` dan menulis `out/anchors.js` (mula babak, untuk bar kemajuan kepala).
  Masa animasi dalam babak (`--t`, `--out-t`) ialah saat dari awal babak.

Selepas menukar suara, skrip atau teks sari kata, jalankan semula (dari folder ini):

```
export NODE_USE_ENV_PROXY=1 NODE_EXTRA_CA_CERTS=/root/.ccr/ca-bundle.crt                     # bekas awan ini sahaja: muat turun Whisper melalui proksi
node ../../.claude/skills/motion-video/scripts/video.mjs transcribe --language ms   # out/voice/words.json
node tools/sarikata.mjs                                                             # betulkan masa, tulis subtitles.srt/.vtt
node tools/timeline.mjs 3.5                                                         # panjang babak, out/anchors.js
```

`out/voice/words.json` dan `out/anchors.js` disimpan dalam git, jadi render tidak perlu Whisper selagi suara tidak berubah.

## Render

```
export MOTION_VIDEO_CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome   # bekas awan ini sahaja
cd video/ceramah-pintu
node ../../.claude/skills/motion-video/scripts/video.mjs check            # saiz teks, masa baca, kontras, pertindihan
node ../../.claude/skills/motion-video/scripts/video.mjs render --draft   # draf separuh saiz (~7 minit)
node ../../.claude/skills/motion-video/scripts/video.mjs render           # akhir: out/di-pintu-nya.mp4
```

`check` meninggalkan satu amaran yang disengajakan: babak 3 (papan kapur) bermula dengan latar yang lapang.

## Sumber

| Teks                          | Sumber                                                                                          |
| ----------------------------- | ----------------------------------------------------------------------------------------------- |
| Suara bacaan sari kata        | Fail pengguna, `audio/suara-sari-kata.wav` (110.6 s, 24 kHz mono)                               |
| Isi ceramah                   | Transkrip auto YouTube (Bahasa Melayu), diambil dengan TinyFish pada 15 Dis 2026                |
| 29:2, 2:129, 48:1 (Arab)      | fawazahmed0/quran-api, edisi `ara-quranuthmanihaf` (Uthmani Hafs)                               |
| 29:2, 48:1 (makna)            | fawazahmed0/quran-api, edisi `msa-abdullahmuhamma` (Basmeih, Tafsir Pimpinan Ar-Rahman), 29:2 dipendekkan |
| Hadis *qadarullah* (Arab)     | fawazahmed0/hadith-api, edisi `ara-muslim`: Sahih Muslim no. 2664 (Kitab al-Qadar), Abu Hurairah r.a. |
| Hadis (makna BM)              | **Terjemahan sendiri**, berpandukan edisi `eng-muslim`                                          |
| Hudaibiyah 6 H, Fathu Makkah 8 H | Tarikh sirah yang masyhur                                                                    |

## Semak sebelum siar

1. **Teks Arab:** bandingkan dengan mushaf dan kitab hadis, termasuk baris. Dalam sumber, `رَسُولࣰ ا` dan `فَتۡحࣰ ا`
   ada ruang selepas tanwin; ruang itu saya buang.
2. **Petikan penceramah:** datang daripada transkrip auto. Dengar semula audio asal untuk minit yang dirujuk dalam `ringkasan.md`.
3. **Angka:** "ribuan tahun" (penceramah kata kira-kira 3,000) dan "sekitar 90 tahun" (Nabi Zakaria) ialah kata
   penceramah. Dakwaan "lebih ramai memeluk Islam dalam 2 tahun" juga kata penceramah, ditanda `*` pada carta.
4. **Suara:** Whisper mendengar "memeluk" sebagai "memerlukan" (dalam suara sekitar 85 s) dan "reda" sebagai "retoh"
   (sekitar 107 s). Dengar dua tempat itu. Jika sebutannya salah, bacaan baris itu perlu dirakam semula.
5. **Hak dan nama:** video ini ringkasan tidak rasmi. Ia tidak memakai rakaman, suara atau gambar penceramah.
   Minta izin penceramah atau pemilik saluran sebelum menyiarkannya atas nama mereka.

## Lesen

- Gaya Newsprint, Glass dan Tech: Blotato ContentSkills (MIT). Fon Hanken Grotesk, Instrument Serif, DM Mono (OFL).
- Amiri dan Amiri Quran (OFL), melalui Fontsource.
- Ikon Lucide (ISC), `icons.LICENSE.txt`.
