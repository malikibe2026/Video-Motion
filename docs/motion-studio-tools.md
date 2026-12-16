# Motion studio: senarai alat (rujukan sahaja)

Senarai 20 repo sumber terbuka untuk pengeluaran video. Ini **rujukan**, bukan kod yang disalin ke repo ini.

Status "Dalam repo ini" merujuk kepada skill atau alat yang sudah ada dan digunakan di sini. Lain-lain belum dipasang.

Pautan telah diperiksa wujud (`git ls-remote`). Lesen **belum disemak** untuk setiap repo, kecuali yang ditanda.

| # | Nama | Guna untuk | Repo | Status dalam repo ini |
|---|---|---|---|---|
| 01 | Remotion | Video dengan React | https://github.com/remotion-dev/remotion | Tidak dipasang. **Lesen khas** (percuma untuk individu dan syarikat kecil sahaja). Semak dahulu |
| 02 | Remotion Skills | Skill video untuk agen | https://github.com/remotion-dev/skills | Tidak dipasang |
| 03 | Anime.js | Koreografi dengan garis masa | https://github.com/juliangarnier/anime | Templat gaya dalam Video-Motion-3 (lihat bahagian 14 pustaka di bawah) |
| 04 | Motion | Animasi UI dan peralihan susun atur | https://github.com/motiondivision/motion | Templat gaya dalam Video-Motion-3 (lihat bahagian 14 pustaka di bawah) |
| 05 | Manim | Ilustrasi, persamaan, video penerangan | https://github.com/ManimCommunity/manim | Gaya dalam `video/gaya-manim` repo ini. Lesen MIT |
| 06 | Lottie (lottie-web) | Animasi vektor ringan | https://github.com/airbnb/lottie-web | Sudah tersedia dalam `motion-video` (`lib lottie`) |
| 07 | Blender MCP | Claude bina dan edit adegan 3D | https://github.com/ahujasid/blender-mcp | Tidak dipasang. Perlu Blender di mesin anda |
| 08 | Three.js | Adegan 3D dan kamera | https://github.com/mrdoob/three.js | Sudah tersedia dalam `motion-video` (`lib three`) |
| 09 | Three GPU Path Tracer | Cahaya dan pantulan realistik | https://github.com/gkjohnson/three-gpu-pathtracer | Tidak dipasang. Perlukan GPU |
| 10 | Jolt Physics | Pelanggaran dan jasad fizikal | https://github.com/jrouwe/JoltPhysics | Tidak dipasang |
| 11 | postprocessing | Bloom, kedalaman medan, warna | https://github.com/pmndrs/postprocessing | Tidak dipasang |
| 12 | three.quarks | Zarah dan VFX | https://github.com/Alchemist0823/three.quarks | Tidak dipasang |
| 13 | Tweakpane | Laras parameter secara langsung | https://github.com/cocopon/tweakpane | Tidak dipasang |
| 14 | ComfyUI | Aliran kerja AI berasaskan nod | https://github.com/Comfy-Org/ComfyUI | Tidak dipasang. Perlukan GPU kuat |
| 15 | CosyVoice | Narasi berbilang bahasa | https://github.com/FunAudioLLM/CosyVoice | Tidak dipasang. Perlukan GPU dan berat |
| 16 | librosa | Pengesanan rentak untuk segerak muzik | https://github.com/librosa/librosa | Sudah ada fungsi `beats` dalam `motion-video` |
| 17 | WhisperX | Sari kata dengan masa setiap perkataan | https://github.com/m-bain/whisperX | Sudah ada fungsi `transcribe` dalam `motion-video` (Whisper) |
| 18 | OBS Studio | Rakaman skrin | https://github.com/obsproject/obs-studio | Aplikasi desktop pada mesin anda sahaja |
| 19 | LosslessCut | Potong pantas tanpa encode semula | https://github.com/mifi/lossless-cut | Aplikasi desktop pada mesin anda sahaja |
| 20 | FFmpeg | Eksport akhir | https://github.com/FFmpeg/FFmpeg | Sudah digunakan untuk render (dipasang di persekitaran) |

## Nota

- **Yang sudah dilindungi oleh `motion-video`:** FFmpeg, Lottie, Three.js, rentak muzik dan Whisper. Tidak perlu pasang semula.
- **Yang berat:** ComfyUI, CosyVoice, Three GPU Path Tracer dan Blender memerlukan GPU. Persekitaran cloud ini tiada GPU.
- **Yang di mesin anda:** OBS dan LosslessCut ialah aplikasi desktop, bukan skill.
- **Remotion:** sudah diputuskan untuk tidak dipasang kerana lesen khas. Kalau mahu guna, semak kelayakan jabatan dahulu.
- **Lesen:** belum disemak untuk repo selain Remotion. Semak fail `LICENSE` setiap repo sebelum guna untuk kerja rasmi.
- **Bukan semua skill:** kebanyakan repo ini ialah pustaka, bukan skill agen. Hanya nombor 02 (Remotion Skills) yang berbentuk skill.

## 14 pustaka animasi: gaya yang ditambah (14 Disember 2026)

Lesen disemak pada 14 Disember 2026 melalui metadata npm/PyPI atau laman repo. Kod pihak ketiga **tidak disalin**:
setiap gaya ditulis semula, dan pustaka dipasang melalui npm atau pip.

| # | Pustaka | Repo | Lesen | Gaya ditambah di |
|---|---|---|---|---|
| 1 | affectUI | https://github.com/flohoeller/affectui-components | MIT | Video-motion-2: port tanpa pustaka (nombor bergolek, teks muncul, kilauan, grid hanyut) |
| 2 | Motion | https://github.com/motiondivision/motion | MIT | Video-Motion-3 `video-tools/gaya/motion` (pegas); Video-motion-2 (pegas tanpa pustaka) |
| 3 | anime.js | https://github.com/juliangarnier/anime | MIT | Video-Motion-3 `video-tools/gaya/anime`; Video-motion-2 (riak grid tanpa pustaka) |
| 4 | Remotion Skills | https://github.com/remotion-dev/skills | Tidak dinyatakan di laman yang disemak | Tidak ditambah. Ini arahan untuk agen AI, bukan gaya video. Remotion sendiri perlu lesen syarikat bagi organisasi lebih 3 orang |
| 5 | lottie-web | https://github.com/airbnb/lottie-web | MIT | Video-Motion-3 `video-tools/gaya/lottie` |
| 6 | Manim | https://github.com/ManimCommunity/manim | MIT | Repo ini: `video/gaya-manim` |
| 7 | Motion Canvas | https://github.com/motion-canvas/motion-canvas | MIT | Video-motion-2: gaya garis masa (`all`, `sequence`, `waitFor`) tanpa pustaka |
| 8 | Konva | https://github.com/konvajs/konva | MIT | Video-Motion-3 `video-tools/gaya/konva` |
| 9 | Two.js | https://github.com/jonobr1/two.js | MIT | Video-Motion-3 `video-tools/gaya/two` |
| 10 | gifenc | https://github.com/mattdesl/gifenc | MIT | Video-Motion-3 `video-tools/gaya/ke-gif.mjs` (eksport GIF) |
| 11 | Shifty | https://github.com/jeremyckahn/shifty | MIT | Video-Motion-3 `video-tools/gaya/shifty` |
| 12 | Lume | https://github.com/lume/lume | MIT | Tidak ditambah: masih alpha (0.3.0-alpha), Three.js sudah meliputi 3D |
| 13 | TweenJS (CreateJS) | https://github.com/CreateJS/TweenJS | MIT | Video-Motion-3 `video-tools/gaya/tweenjs`. Pustaka sudah lama tidak dikemas kini |
| 14 | Ola | https://github.com/franciscop/ola | MIT | Video-Motion-3 `video-tools/gaya/ola` |

Pembahagian:

- **Video-Motion (repo ini):** Manim, kerana repo ini sudah ada `video/manim-demo` dan alat Python.
- **Video-motion-2:** skill `motion-design` guna enjin `seek(t)` tanpa pustaka, jadi gaya yang sesuai ditulis semula di sana.
- **Video-Motion-3:** `video-tools` berasaskan npm, jadi pustaka JavaScript dipasang terus dan setiap satu ada templat.

## Blotato ContentSkills: gaya carta (14 Disember 2026)

[blotato/contentskills](https://github.com/blotato/contentskills) (MIT, Hak Cipta (c) 2026 Blotato) ialah submodule
`contentskills` dalam Video-Motion-3, dikunci pada commit `003a60a`. Repo itu ada 20 tema. Tiga tema dipindah ke
`video/gaya-blotato` repo ini: `tech`, `newsprint` dan `glass`.

Berbeza dengan 14 pustaka di atas, **kod Blotato disalin** (kit, carta D3, fon OFL) bersama `LICENSE` MIT.
Dua fail carta diubah suai sedikit untuk teks Bahasa Malaysia. Butiran ada dalam `video/gaya-blotato/README.md`.
Tema `gta6` (meniru seni kulit GTA VI) dan kit UI ChatGPT, Claude dan Instagram tidak diambil kerana risiko tanda dagangan.

### Contoh guna: video dakwah "Menjaga Lisan"

`video/dakwah-lisan` memakai gaya `newsprint` (palet, fon, kad putih, cop merah) dengan skill `motion-video`:
60 saat, 9:16, tanpa audio. Teks ayat, hadis dan rujukan berada dalam `teks.js`. Sumber dan senarai semak sebelum
siar ada dalam `video/dakwah-lisan/README.md`.

### Contoh guna: ringkasan ceramah "Di Pintu-Nya"

`video/ceramah-pintu` meringkaskan ceramah YouTube (transkrip diambil dengan TinyFish) dalam 114.5 saat, 9:16, dengan
suara bacaan dan sari kata yang ikut masa suara (dalam video dan fail `.srt`/`.vtt`). Panjang babak ditetapkan
oleh `transcribe` dan `tools/timeline.mjs` daripada suara. Setiap bab memakai gaya repo yang berlainan dalam satu palet Newsprint:
Newsprint, Manim (kapur), Glass, Tech (garis cahaya) dan carta gaya `statistik-ujian`. Ringkasan bertulis dan senarai
semak sebelum siar ada dalam `video/ceramah-pintu/ringkasan.md` dan `README.md`.

### Contoh guna: produk 3D terurai "Rekod R1"

`video/ujian-3d` ialah babak ujian 5 saat, 9:16, gaya iklan produk 3D (pandangan terurai di atas latar studio
satu warna). Dibina dengan skill `motion-video` dan `lib three` (three.js), tanpa Blender: bentuk `ExtrudeGeometry`
dan `RoundedBoxGeometry`, bahan `MeshPhysicalMaterial`, pencahayaan `RoomEnvironment`, dan UI skrin `CanvasTexture`
yang bergerak. Produk dan jenamanya rekaan. Had dan cara ubah ada dalam `video/ujian-3d/README.md`.

`video/ujian-3d-susu` memakai kaedah yang sama untuk produk sebenar (tin susu): label dibuka daripada satu gambar
hadapan dengan `tools/buka-label.py` dan dibalut pada silinder; penutup, kerajang, sudu dan syiling nutrien dibina
dalam kod. Senarai semak sebelum siar (hak jenama, dakwaan label) ada dalam README projek itu.
