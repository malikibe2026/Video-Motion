# Ujian 3D — "Rekod R1" (5 s, 9:16)

Babak ujian gaya iklan produk 3D: produk siap → terurai lapisan demi lapisan di atas latar studio oren satu warna. Rujukan gaya: hantaran Threads mrkokom (tangkap layar pengguna). Tiada aset atau jenama rujukan disalin.

**Produk ini rekaan.** "Rekod R1", logo R, UI "Banci Isi Rumah" dan semua angka pada skrin dicipta untuk ujian ini sahaja. Bukan produk atau sistem sebenar.

## Fail

| Fail | Isi |
|---|---|
| `scenes/01-terurai.html` | Satu-satunya babak: three.js (model, cahaya, gerakan) + HTML (kicker, tajuk) |
| `video.json` | 1080x1920, 30 fps, 5 s, tanpa bunyi (`"sfx": false`) |
| `direction.md` | Fakta, konsep, palet, rentak |
| `lib/three/` | three.js r186: hanya fail yang dipakai (teras + 2 addon) |
| `out/rekod-r1-ujian.mp4` | Master; `-compressed.mp4` untuk muat naik |

## Rentak

| s | Apa berlaku |
|---|---|
| 0.0–0.9 | Tablet siap berpusing perlahan; skrin hidup, cahaya kilau melintas, cincin 78% mula naik |
| 0.9–2.5 | Terurai: skrin ke depan, stylus ke sisi, kemudian rangka, papan litar, bateri, penutup belakang (sela 0.06 s setiap lapisan); kamera tarik ke belakang |
| 1.7 | Baris baru "IR-0412-037 BARU" masuk ke senarai |
| 2.55–2.8 | Tajuk "Satu peranti. / Semua data." naik |
| 2.5–5.0 | Lapisan terapung halus (fasa berbeza setiap lapisan); cincin berhenti di 92% |

## Cara bina (three.js)

- **Bentuk:** `ExtrudeGeometry` dari segi empat bucu bulat (kepingan nipis, boleh berlubang) + `RoundedBoxGeometry` (bumper, cip, bateri).
- **Bahan:** `MeshPhysicalMaterial` untuk kaca (clearcoat), aluminium dan tembaga (metalness), getah dan grafit (roughness tinggi).
- **Cahaya:** `RoomEnvironment` melalui PMREM (pantulan studio) + lampu kunci berbayang + lampu rim hangat + `HemisphereLight` oren.
- **Warna:** `ACESFilmicToneMapping`, exposure 1.05.
- **UI skrin:** `CanvasTexture` dilukis semula setiap bingkai daripada masa `t` (cincin, kiraan, baris baru, kilau).
- **Gerakan:** semua dikira daripada `ms` dalam `__video.on` (kontrak seek motion-video), tanpa pemasa. Easing `ioKubik` untuk kamera dan putaran, `ioQuint` untuk setiap lapisan.

## Ubah

- **Teks:** cari `.tajuk` dan `.kicker` dalam babak.
- **Warna latar:** `.studio` (gradien radial) + `HemisphereLight` (warna tanah).
- **Jarak terurai:** argumen kedua `keluar[x,y,z]` dalam setiap `bahagianBaru(...)`.
- **Saiz akhir produk:** `const jarak = 6.4 + 5.5 * buka` (nombor kedua lebih besar = produk lebih kecil).

## Render

```bash
export MOTION_VIDEO_CHROME=/opt/pw-browsers/chromium-1243/chrome-linux64/chrome   # hanya di bekas awan ini
node ../../.claude/skills/motion-video/scripts/video.mjs check
node ../../.claude/skills/motion-video/scripts/video.mjs still --scene 1 0 3.2 4.9
node ../../.claude/skills/motion-video/scripts/video.mjs render
```

## Had yang diketahui

- **Tiada kedalaman medan (DOF).** Rujukan ada kabur latar; di sini semua lapisan tajam. Boleh tambah `BokehPass`, tetapi berat pada pemaparan perisian.
- **Geometri ringkas.** Tiada skru, port, teks timbul atau tekstur permukaan halus. Nampak "render" yang bersih, belum setaraf model Blender.
- **Pemaparan perisian (SwiftShader).** Bekas ini tiada GPU; render lebih perlahan daripada komputer biasa.
- **`check` tidak nampak WebGL.** Amaran "near-empty" ialah positif palsu: semakan hanya membaca lapisan HTML. Semak komposisi 3D dengan `still`.
