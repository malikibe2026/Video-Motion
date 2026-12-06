# SPEC — "Jangan terlalu yakin dengan usia mudamu" (TikTok dakwah)

GOAL:    Penonton berhenti sejenak, sedar ajal tidak kenal usia, dan rasa terdorong untuk mendekatkan diri kepada Allah.
SOURCE:  Storyboard pengguna (assets/src/storyboard.jpg, 10 panel) + petikan artikel Addin oleh Dr Mohd Afifuddin Mohamad.
         Semua ayat di skrin ialah teks sumber (verbatim atau dipendekkan), tiada dakwaan baharu.
OUTPUT:  HyperFrames, 1080 x 1920, 30 fps, MP4 H.264
TIME:    62.0 s x 30 = 1860 frames. Tiada muzik (kandungan dakwah; pengguna boleh tambah nasyid/suara dalam TikTok).

LOOK:    Medium = gambar foto storyboard (bahagian tanpa teks dipotong, dibesarkan 2.1–3.5x).
         Ground: versi kabur + gelap 42% gambar babak yang sama (bukan void hitam).
         Tetingkap foto: 1080 x 1180 dari atas, bahagian bawah 460 px pudar ke rgba(8,7,6,.94).
         Ink #FFFFFF; accent #FFD21F (kuning storyboard) — hanya pada frasa kunci, satu per babak, dan cip masa.
         Display: Oswald 600, 68 px, line-height 78 px, tracking 0; cip Oswald 700 38 px caps, tracking .08em.
         Hook: Oswald 700 80 px caps. "Kematian" / "Ingatlah,": Playfair Display 900 italic (ikut panel 9/10 storyboard).
         Treatment foto: grade hangat-filem, vignette .28, grain .10 (media-treatment).
OBJECTS: telefon (WhatsApp), keluarga, meja kerja, telefon berdering, almari & kasut, potret dalam bingkai,
         kubur, jam pasir, pengebumian, lelaki bersujud/duduk di masjid.
MOTION:  Kamera: satu gerakan per babak (push 1.00→1.07, pull 1.06→1.00, atau pan ±40 px), ease "none"/sine.inOut.
         Teks: setiap baris "dicetak" dengan clip-path kiri→kanan, 0.55 s power3.out, stagger 0.14 s antara baris.
         Cip masa: scaleX 0→1 dari kiri, 0.30 s power4.out. Selepas mendarat, teks TIDAK bergerak.
         Potong babak: hard cut.
SHOTS:
  s1  0.0–5.4   P1 telefon. Frame 0 = hook "JANGAN TERLALU YAKIN / DENGAN USIA MUDAMU" (sudah penuh di frame 0) hingga 2.6.
                2.7 cip SEMALAM + "Dia masih membalas / mesej WhatsApp."; gelembung menaip 2.95 (bunyi notifikasi).
  s2  5.4–8.8   P2 keluarga, pull-back. cip PAGI TADI. "Masih ketawa bersama / keluarga."
  s3  8.8–13.2  P3 kerja, pan. cip BEBERAPA JAM SEBELUMNYA. impian, kerjaya, masa depan.
  s4  13.2–17.4 P4 telefon berdering, 3 getaran. cip HARI INI (putih — titik pusing). whoosh pada potongan.
  s5  17.4–21.8 P5 almari, pan. "Pakaian masih tersusun / di almari, kasut masih / berada di tempatnya,"
  s6  21.8–26.0 Potret dalam bingkai, warna → kelabu (0.8–2.4 s). "...sudah pergi buat selama-lamanya." Senyap.
  s7  26.0–29.6 P6 kubur matahari terbit, push. "Begitulah hakikat kehidupan..."
  s8  29.6–36.6 P3 (kerja) → potong ke kubur dekat pada 3.0 s. "Kita terlalu sibuk..." → "...bukan jaminan panjang umur."
  s9  36.6–45.0 P9 jam pasir penuh skrin. riser → impak pada "Kematian" (36.8). 4 baris berturut.
  s10 45.0–48.6 P8 pengebumian, pull. "Kita perlu bersedia untuk menghadapi pengakhiran."
  s11 48.6–56.4 P10 masjid penuh skrin, pull-back. "Oleh itu... lebih dekat dengan Allah..." 5 baris.
  s12 56.4–62.0 Kad akhir: "Ingatlah," + jalur kuning berus: "Dunia ini tempat persinggahan. / Akhirat ialah destinasi yang kekal."
                Kredit petikan. Tahan ≥ 3 s.
BANNED:  void gelap kosong; glow/bloom/partikel; semua teks fade+slide-up; teks bergerak semasa dibaca;
         logo di sudut; teks di bawah y=1330 atau di bawah rel kanan (x > 960); teks yang dibakar dalam panel asal.
QA:      frame 0 (hook terbaca), 3.2 (gelembung), 14.5 (getaran), 24.5 (potret kelabu), 37.2 (Kematian),
         54.5 (5 baris), 60 (kad akhir) — tiada teks terpotong, tiada pertindihan, semua dalam jalur 168–1330.

---
## v2 (selepas maklum balas "video tak cantik")

Masalah v1 (pengguna): separuh bawah kosong, gambar kabur, teks kecil & membosankan, terlalu gelap & statik.

LOOK v2:  Foto PENUH SKRIN 1080x1920; panel dibesarkan 4x dengan ESRGAN (UpscalerJS esrgan-thick), bukan Lanczos.
          Kamera: punch-in 1.12→1.00 (0.75 s expo.out) setiap babak + pan mendatar merentasi adegan sepanjang babak.
          Gred ikut cerita: kenangan (s1–s3) warm-daylight .55 + light leak pada potongan; "hari ini" (s4–s10) muted-editorial .40;
          jam pasir deep-contrast .35; masjid & kad akhir warm-daylight .45 (harapan). Vignette ≤ .20, grain ≤ .06.
TYPE v2:  Oswald 700, 100–124 px (dikira ikut lebar sebenar fon), 2–3 frasa pendek satu masa, diganti setiap 1.6–2.5 s.
          Perkataan muncul satu-satu: scale .55→1, back.out(2.2), stagger 0.07 s. Satu frasa kunci kuning setiap babak.
          Slot atas (y 330+, lebar ≤ 730) atau slot bawah (berakhir y 1206, lebar ≤ 626) — dipilih supaya tidak menutup wajah.
TIME v2:  63.4 s.

---
## v3 (selepas maklum balas "sepatutnya ada gerak-gerak, macam WhatsApp live menaip")

Babak utama kini grafik bergerak sebenar (tools/mg.py), bukan foto statik:
- s1  Hook atas foto → telefon naik; chat dengan "Mak": mesej masuk, menaip secara langsung dalam kotak input
      (kekunci papan kekunci menyala), hantar, tanda ✓✓ kelabu → biru, "sedang menaip..." + titik, balasan masuk.
- s2  Jejantas kamera (bingkai fokus) → denyar → polaroid jatuh & "terdedah" perlahan.
- s3  Foto kerja + notifikasi bertindan (Kalendar, "Bos: Tolong siapkan ini ASAP", Nota impian) dengan getaran.
- s4  Skrin panggilan "Memanggil... Along" (gelang berdenyut) → "Tiada jawapan" → chat: kaunter panggilan
      tidak dijawab (1→2→3), mesej Mak dengan satu ✓ kelabu (tidak sampai), "terakhir dilihat semalam".
- s8  Senarai "Rancangan hidup" ditulis satu-satu (2027/2028/2030/"Nanti — Bertaubat") → potong ke kubur.
- s9  Jam pasir vektor berpusing masuk, pasir mengalir sepanjang babak.
- Semua foto lain: tolak masuk berterusan 1.00→1.07 + pan.
- Bunyi: pop, menaip, klik hantar, ping notifikasi, ralat panggilan, klik senarai.
TIME v3: 70.0 s.
