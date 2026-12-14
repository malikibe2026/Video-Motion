"""Gaya Manim: tiga adegan video menegak (9:16) dalam gaya khas Manim.

1. TulisDanUbah : teks ditulis, kemudian bentuk dan perkataan berubah (morph) dari satu ke satu.
2. GrafFungsi   : paksi dilukis, lengkung data dilukis, titik bergerak dengan nilai dikira serentak.
3. GridPeratus  : grid 10x10 diisi petak demi petak hingga peratus sasaran.

Render (1080x1920, 30 fps):
    manim -r 1080,1920 --fps 30 gaya_manim.py TulisDanUbah GrafFungsi GridPeratus
Draf cepat (540x960, 15 fps):
    manim -ql -r 540,960 --fps 15 gaya_manim.py GridPeratus

Hanya guna Text (Pango), tidak perlu LaTeX (DecimalNumber dan MathTex memerlukan LaTeX, jadi tidak digunakan). Semua teks dan angka ialah contoh.
Manim Community Edition: lesen MIT, https://github.com/ManimCommunity/manim
"""
from manim import (
    DOWN, LEFT, RIGHT, UP, Axes, Circle, Create, Dot, FadeIn, FadeOut,
    GrowFromCenter, LaggedStart, Line, RoundedRectangle, Scene, Square,
    Text, Transform, TransformMatchingShapes, Triangle, ValueTracker, VGroup, Write, always_redraw,
    config, linear, rate_functions, smooth,
)

# Bingkai menegak 9:16: 9 unit lebar, 16 unit tinggi
config.frame_width = 9
config.frame_height = 16
config.background_color = "#0A1330"

PUTIH = "#F4F6FB"
BIRU = "#2F6BFF"
HIJAU = "#5BE3B0"
KUNING = "#FFD166"
KELABU = "#7C86A6"
FON = "Inter"


def label_gaya(teks):
    return Text(teks, font=FON, font_size=22, color="#8FB4FF", weight="SEMIBOLD").to_corner(UP + LEFT, buff=0.5)


class TulisDanUbah(Scene):
    """Gaya klasik Manim: Write, Transform dan TransformMatchingShapes."""

    def construct(self):
        self.add(label_gaya("MANIM · TULIS DAN UBAH"))
        tajuk = Text("Data", font=FON, font_size=110, color=PUTIH, weight="BOLD").shift(UP * 4.2)
        self.play(Write(tajuk), run_time=1.0)

        # Bentuk berubah: segi tiga -> segi empat -> bulatan, sambil berputar
        bentuk = Triangle(color=BIRU, stroke_width=14).scale(1.8)
        self.play(GrowFromCenter(bentuk), run_time=0.6)
        for k, baru in enumerate((Square(color=HIJAU, stroke_width=14).scale(1.6),
                                  Circle(color=KUNING, stroke_width=14).scale(1.7)), start=1):
            self.play(Transform(bentuk, baru.rotate(1.2 * k)), tajuk.animate.scale(1 + .04 * (-1) ** k),
                      run_time=0.8, rate_func=smooth)

        # Huruf yang sama bergerak ke tempat baharu: "Data" -> "Data Rasmi"
        tajuk2 = Text("Data Rasmi", font=FON, font_size=110, color=PUTIH, weight="BOLD").shift(UP * 4.2)
        self.play(TransformMatchingShapes(tajuk, tajuk2), bentuk.animate.scale(0.8).set_color(BIRU), run_time=1.1)

        sub = Text("disemak · disahkan · diterbitkan", font=FON, font_size=34, color=KELABU).shift(DOWN * 3.6)
        self.play(FadeIn(sub, shift=UP * 0.4), bentuk.animate.rotate(2.4), run_time=1.0)
        self.play(bentuk.animate.rotate(-1.5).scale(1.15), sub.animate.shift(UP * 0.2), run_time=0.8)
        self.play(FadeOut(VGroup(tajuk2, bentuk, sub), shift=DOWN * 0.6), run_time=0.7)


class GrafFungsi(Scene):
    """Gaya Manim untuk penerangan: paksi, lengkung dan ValueTracker."""

    def construct(self):
        self.add(label_gaya("MANIM · GRAF DAN PENJEJAK NILAI"))
        tajuk = Text("Trend Bulanan", font=FON, font_size=80, color=PUTIH, weight="BOLD").shift(UP * 5.6)
        self.play(Write(tajuk), run_time=0.8)

        paksi = Axes(x_range=[0, 12, 1], y_range=[0, 100, 20], x_length=7.2, y_length=7.0,
                     axis_config={"color": KELABU, "stroke_width": 4, "include_tip": False}).shift(DOWN * 0.4)
        self.play(Create(paksi), run_time=1.0)

        def nilai(x):  # data contoh: trend naik dengan alun bermusim
            return 30 + 4.2 * x + 9 * __import__("math").sin(x * 0.9)

        lengkung = paksi.plot(nilai, x_range=[0, 12], color=HIJAU, stroke_width=10)
        self.play(Create(lengkung), run_time=1.6, rate_func=linear)

        x = ValueTracker(0)
        titik = always_redraw(lambda: Dot(paksi.c2p(x.get_value(), nilai(x.get_value())), radius=0.16, color=KUNING))
        garis = always_redraw(lambda: paksi.get_vertical_line(paksi.c2p(x.get_value(), nilai(x.get_value())),
                                                              color=KUNING, stroke_width=4))
        nombor = always_redraw(lambda: Text(f"{nilai(x.get_value()):.1f}", font=FON, font_size=56, color=KUNING,
                                            weight="BOLD").next_to(titik, UP, buff=0.3))
        bulan = always_redraw(lambda: Text(f"Bulan {int(x.get_value()) + 1:02d}", font=FON, font_size=36,
                                           color=PUTIH).shift(DOWN * 5.2))
        self.play(FadeIn(titik), FadeIn(garis), FadeIn(nombor), FadeIn(bulan), run_time=0.4)
        self.play(x.animate.set_value(11.9), run_time=3.0, rate_func=rate_functions.ease_in_out_sine)
        self.play(FadeOut(VGroup(paksi, lengkung, titik, garis, nombor, bulan, tajuk), shift=UP * 0.5), run_time=0.7)


class GridPeratus(Scene):
    """Grid 10x10 (setiap petak = 1%), diisi dengan LaggedStart hingga peratus sasaran."""

    PERATUS = 73

    def construct(self):
        self.add(label_gaya("MANIM · GRID PERATUS"))
        tajuk = Text("Kadar Respons", font=FON, font_size=80, color=PUTIH, weight="BOLD").shift(UP * 5.6)
        self.play(FadeIn(tajuk, shift=DOWN * 0.3), run_time=0.6)

        petak = VGroup(*[RoundedRectangle(corner_radius=0.06, width=0.56, height=0.56, stroke_width=0,
                                          fill_color="#1E2A55", fill_opacity=1) for _ in range(100)])
        petak.arrange_in_grid(rows=10, cols=10, buff=0.1).shift(UP * 0.6)
        self.play(LaggedStart(*[GrowFromCenter(p) for p in petak], lag_ratio=0.01), run_time=1.2)

        kira = ValueTracker(0)
        nombor = always_redraw(lambda: Text(f"{kira.get_value():.0f}%", font=FON, font_size=130, color=HIJAU,
                                            weight="BOLD").shift(DOWN * 4.6))
        self.add(nombor)
        isi = [p.animate.set_fill(HIJAU) for p in petak[: self.PERATUS]]
        self.play(LaggedStart(*isi, lag_ratio=0.03), kira.animate.set_value(self.PERATUS), run_time=2.6)

        # Petak yang terisi berdenyut sekali, garis bawah dilukis
        garis = Line(LEFT * 3.4, RIGHT * 3.4, color=HIJAU, stroke_width=6).shift(DOWN * 5.7)
        self.play(LaggedStart(*[p.animate.scale(1.15) for p in petak[: self.PERATUS]], lag_ratio=0.005),
                  Create(garis), run_time=0.8)
        self.play(LaggedStart(*[p.animate.scale(1 / 1.15) for p in petak[: self.PERATUS]], lag_ratio=0.005),
                  run_time=0.6)
        self.play(FadeOut(VGroup(petak, tajuk, garis, nombor), shift=DOWN * 0.5), run_time=0.7)
