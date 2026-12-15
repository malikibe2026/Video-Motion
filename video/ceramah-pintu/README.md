# Video dakwah: Di Pintu-Nya (ringkasan ceramah)

Ringkasan ceramah **"Jangan Gelisah, Sedih, Kecil Hati! Kalau Tak Diberi Oleh Allah"** oleh Habib Ali Zaenal Abidin
Al-Hamid (Qamarun Channel, 3 Nov 2024, https://youtu.be/dhb4y8p2POY). Ringkasan penuh bertulis ada dalam
**`ringkasan.md`**.

- **Format:** 95 saat, 9:16 (1080x1920, 30 fps), tanpa audio.
- **Sari kata:** dibakar dalam video, perkataan aktif atas pil merah. Juga fail berasingan: `out/subtitles.srt` dan `out/subtitles.vtt`.
- **Konsep "Pintu":** datang daripada kata penceramah, *berdiri di pintu Allah*. Satu gerbang runcing bergaris dakwat
  membuka dan menutup video. Setiap bab ialah "bilik" dalam gaya repo yang berbeza, tetapi palet, jenis huruf,
  kepala dan sari kata kekal sama.

| Masa     | Adegan           | Gaya (sumber dalam repo)                         | Isi                                                     |
| -------- | ---------------- | ------------------------------------------------ | ------------------------------------------------------- |
| 0–7 s    | `01-pintu`       | Blotato Newsprint (`video/gaya-blotato`)         | Pintu renggang: "Tak diberi pun satu pemberian."        |
| 7–21 s   | `02-ujian`       | Blotato Newsprint                                | Nikmat dan musibah dicop UJIAN; Al-'Ankabut 29:2        |
| 21–35 s  | `03-adab`        | Manim (`video/gaya-manim`): tulis dan ubah kapur | Mudah berdoa, sukar bertahan; perintah → rayuan         |
| 35–47 s  | `04-analogi`     | Blotato Glass                                    | Anak 6 tahun minta Mercedes; hikmah memberi dan menahan |
| 47–61 s  | `05-sejarah`     | Blotato Tech / garis cahaya                      | Nabi Ibrahim (2:129) → Nabi Muhammad SAW; Nabi Zakaria  |
| 61–76 s  | `06-hudaibiyah`  | Newsprint + carta (`video/statistik-ujian`)      | Laluan dihalang; Al-Fath 48:1; 19 tahun berbanding 2    |
| 76–86 s  | `07-hikmah`      | Blotato Newsprint                                | Hadis *qadarullah*; helai ZAHIR diselak, HIKMAH terdedah |
| 86–95 s  | `08-tutup`       | Blotato Newsprint                                | Pintu terbuka luas; "Tetap di pintu-Nya."; kredit       |

## Ubah teks

- **Teks pada skrin:** `teks.js`. `*perkataan*` jadi kata kunci merah serif condong dalam tajuk.
- **Sari kata:** `sarikata.json` (masa dalam saat video). Selepas mengubahnya, jalankan `node tools/sarikata.mjs`.
  Ia menulis `out/voice/words.json` (untuk sari kata dalam video) serta `out/subtitles.srt` dan `.vtt`, dan memberi
  amaran jika satu kiu terlalu laju (lebih 3.1 perkataan sesaat).

## Render

```
export MOTION_VIDEO_CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome   # bekas awan ini sahaja
cd video/ceramah-pintu
node tools/sarikata.mjs                                                    # sari kata dahulu
node ../../.claude/skills/motion-video/scripts/video.mjs check            # saiz teks, masa baca, kontras, pertindihan
node ../../.claude/skills/motion-video/scripts/video.mjs render --draft   # draf separuh saiz (~6 minit)
node ../../.claude/skills/motion-video/scripts/video.mjs render           # akhir: out/di-pintu-nya.mp4
```

`check` meninggalkan satu amaran yang disengajakan: babak 3 (papan kapur) bermula dengan latar yang lapang.

## Sumber

| Teks                          | Sumber                                                                                          |
| ----------------------------- | ----------------------------------------------------------------------------------------------- |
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
4. **Hak dan nama:** video ini ringkasan tidak rasmi. Ia tidak memakai rakaman, suara atau gambar penceramah.
   Minta izin penceramah atau pemilik saluran sebelum menyiarkannya atas nama mereka.

## Lesen

- Gaya Newsprint, Glass dan Tech: Blotato ContentSkills (MIT). Fon Hanken Grotesk, Instrument Serif, DM Mono (OFL).
- Amiri dan Amiri Quran (OFL), melalui Fontsource.
- Ikon Lucide (ISC), `icons.LICENSE.txt`.
