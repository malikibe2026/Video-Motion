# Lyric talking-head (9:16)

Tukar rakaman landskap (16:9) seseorang menyanyi kepada video lirik menegak
9:16 untuk TikTok / Reels / Shorts.

Apa yang dibuat:

- **Kamera maya ikut wajah**: syot lebar atau zum dekat (punch-in) pada orang
  yang dipilih, dengan gerakan licin dan "bump" zum pada perkataan penting.
- **Gred warna sinematik**: tona hangat, bloom dan vignet. Gred boleh berubah
  ikut lirik (sejuk untuk "pantai", panas untuk "api").
- **Sari kata karaoke**: perkataan bertukar warna mengikut masa nyanyian
  (masa perkataan daripada Whisper), dengan pratonton baris seterusnya.
- **Kesan ikut lirik**: kata kunci kinetik (termasuk kaligrafi Arab dan garis
  potong), sinar cahaya, letupan kilauan, mutiara terapung, hati, garis gunung,
  ombak, bara api dan light leak.

Semua data khusus untuk satu video (lirik, masa, syot, kesan, tajuk) disimpan
dalam fail konfigurasi JSON. Ia **tidak** disimpan dalam repo kerana mungkin
mengandungi lirik berhak cipta atau maklumat peribadi.

## Aliran kerja

```bash
# 1. Audio 16 kHz untuk transkripsi
ffmpeg -i source.mp4 -vn -ac 1 -ar 16000 audio16.wav

# 2. Transkrip dengan masa setiap perkataan (faster-whisper)
python3 transcribe.py audio16.wav medium transcript.json "prompt tajuk lagu"

# 3. Kesan wajah (model YuNet: huggingface.co/opencv/face_detection_yunet)
python3 faces.py source.mp4 faces.json face_detection_yunet_2023mar.onnx

# 4. Bina lyrics.json (baris + perkataan + masa) dan config.json
#    (lihat config.example.json), kemudian semak beberapa kerangka:
python3 render.py config.json stills --stills 5,20,60

# 5. Render master berkualiti tinggi, kemudian mampat untuk muat naik
python3 render.py config.json master.mp4 --crf 16 --preset fast
ffmpeg -i master.mp4 -c:v libx264 -b:v 1200k -pass 1 -an -f null /dev/null
ffmpeg -i master.mp4 -c:v libx264 -b:v 1200k -pass 2 -c:a aac -b:a 128k \
  -movflags +faststart final.mp4
```

## Format `lyrics.json`

```json
{"lines": [
  {"text": "Baris satu", "start": 1.75, "end": 7.7,
   "words": [{"w": "Baris", "s": 1.75, "e": 2.0}, {"w": "satu", "s": 2.0, "e": 4.3}]}
]}
```

## Keperluan

`ffmpeg`, `numpy`, `opencv-python-headless` (5.x, untuk `FaceDetectorYN`),
`Pillow` dengan sokongan raqm (untuk teks Arab), dan `faster-whisper`.

## Muzik latar karaoke yang ikut penyanyi

Kalau penyanyi menyanyi tanpa muzik (tempo bebas), regangkan muzik karaoke
supaya setiap baris bermula serentak dengan nyanyian. Suara tidak diubah,
jadi penyegerakan bibir dalam video kekal tepat:

```bash
python3 align_backing.py anchors.json karaoke.mp3 backing.wav --pitch -3.8 --duration 115.6
```

`anchors.json` memadankan masa mula setiap baris dalam video (`v`) dengan
masa mula baris yang sama dalam karaoke (`k`). Masa karaoke boleh didapati
dengan menjalankan `transcribe.py` pada lagu karaoke (jika ada vokal latar)
dan grid rentak (`librosa.beat.beat_track`). Nilai `--pitch` ialah anggaran
beza nada dalam semiton. Penyanyi tanpa iringan biasanya lari nada, jadi
semak dengan telinga.
