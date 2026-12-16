# Ujian 3D — tin Nutricious Plant Plus (5 s, 9:16)

Babak ujian gaya iklan produk 3D untuk produk sebenar: tin NutriCare "Nutricious Plant Plus" 850 g terurai di studio biru. Gaya sama dengan `video/ujian-3d` (Rekod R1).

**Status: ujian dalaman, belum untuk siaran.** Lihat "Sebelum siar" di bawah.

## Fail

| Fail | Isi |
|---|---|
| `assets/tin-asal.jpg` | Gambar yang diberi pengguna (500x500 px, mockup 3D) |
| `tools/buka-label.py` | Buka label silinder daripada gambar hadapan → `assets/label.jpg` (separuh hadapan + cerminnya di belakang) |
| `scenes/01-tin.html` | Babak: tin, penutup, kerajang, sudu, 8 syiling nutrien, tajuk |
| `direction.md` | Fakta (dari label), konsep, palet, rentak |
| `out/nutricious-ujian.mp4` | Master; `-compressed.mp4` untuk muat naik |

## Rentak

| s | Apa berlaku |
|---|---|
| 0.0–0.5 | Tin tertutup berpusing perlahan |
| 0.55–2.2 | Penutup naik, kerajang naik, sudu keluar dari serbuk; kamera berundur |
| 1.3–2.7 | 8 syiling (Ca, B12, Fe, D3, Zn, C, Mg, Se) melambung keluar dari mulut tin ke kiri dan kanan |
| 2.45–2.7 | Tajuk "28 vitamin / & mineral." |
| 2.7–5.0 | Semua terapung halus |

## Sebelum siar

1. **Hak jenama.** Siar hanya jika anda pemilik jenama atau penjual sah yang dibenarkan guna label dan nama produk.
2. **Dakwaan.** Tajuk dan syiling hanya mengulang label ("Formulated with 28 Essential Vitamins and Minerals" dan senarai nutrien). Jangan tambah dakwaan kesihatan (contoh: tingkatkan imun, kawal gula). Dakwaan nutrien makanan tertakluk kepada Peraturan-Peraturan Makanan 1985; sahkan dengan pengeluar atau KKM jika ragu.
3. **Isi dalam ialah andaian.** Penutup plastik, kerajang dan sudu ialah reka bentuk lazim tin susu, bukan diukur daripada produk ini. Semak dengan tin sebenar (warna penutup, ada sudu atau tidak, bentuk sudu).
4. **Label resolusi rendah.** Gambar asal 500 px dibesarkan; tulisan kecil pada label kabur. Untuk versi akhir, minta fail label rata resolusi tinggi (PDF/AI) daripada pengeluar, kemudian ukur semula pemalar dalam `tools/buka-label.py` atau petakan terus.

## Ubah dan render

- Label baru: `python3 -I tools/buka-label.py assets/tin-asal.jpg assets/label.jpg` (pemalar ukuran di atas fail).
- Warna studio: `.studio` + `HemisphereLight`. Senarai syiling: `nutrien` dan `sasaran` dalam babak.

```bash
export MOTION_VIDEO_CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome   # hanya di bekas awan ini
node ../../.claude/skills/motion-video/scripts/video.mjs still --scene 1 0 2.2 4.9
node ../../.claude/skills/motion-video/scripts/video.mjs render
```

Render 5 s ambil ~76 s di sini (pemaparan perisian, tiada GPU). `check` tidak nampak WebGL: amaran "near-empty" ialah positif palsu.
