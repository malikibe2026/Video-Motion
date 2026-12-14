# Gaya Manim

Tiga adegan video menegak (1080x1920, 30 fps) dalam gaya khas [Manim Community](https://github.com/ManimCommunity/manim) (lesen MIT).

| Adegan | Gaya | Tempoh |
|---|---|---|
| `TulisDanUbah` | Teks ditulis (`Write`), bentuk berubah segi tiga → segi empat → bulatan (`Transform`), huruf berpindah ke perkataan baharu (`TransformMatchingShapes`) | ~7 s |
| `GrafFungsi` | Paksi dan lengkung dilukis (`Create`), titik bergerak di sepanjang lengkung dengan nilai dikira serentak (`ValueTracker` + `always_redraw`) | ~7.5 s |
| `GridPeratus` | Grid 10x10 (setiap petak 1%) diisi berperingkat (`LaggedStart`) hingga peratus sasaran | ~6.5 s |

## Pasang

```bash
python3 -m venv .venv && . .venv/bin/activate
pip install manim
```

Linux perlu pustaka Pango dan Cairo dahulu (contoh Ubuntu: `sudo apt-get install libpango1.0-dev libcairo2-dev pkg-config`).
LaTeX **tidak** diperlukan: adegan ini hanya guna `Text`.

## Render

```bash
cd video/gaya-manim
manim -r 1080,1920 --fps 30 gaya_manim.py TulisDanUbah GrafFungsi GridPeratus
# Draf cepat:
manim -ql -r 540,960 --fps 15 gaya_manim.py GridPeratus
```

Hasil di `media/videos/gaya_manim/1920p30/`.

## Nota

- Teks dan angka ialah contoh. Tukar `PERATUS` dalam `GridPeratus` dan fungsi `nilai()` dalam `GrafFungsi` untuk data sebenar.
- `DecimalNumber` dan `MathTex` memerlukan LaTeX, jadi nombor dipaparkan dengan `Text`.
