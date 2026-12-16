"""Buka label tin daripada gambar hadapan (unwrap silinder) untuk tekstur three.js.

Guna: python3 -I tools/buka-label.py assets/tin-asal.jpg assets/label.jpg
Ukuran di bawah diambil daripada gambar 500x500 yang diberi. Gambar lain perlu diukur semula.
"""
import sys
import numpy as np
import cv2

src, out = sys.argv[1], sys.argv[2]
img = cv2.imread(src).astype(np.float32)

CX, R = 249.5, 185.5           # paksi dan jejari badan tin (piksel)
Y_ATAS, Y_BAWAH = 55.0, 452.0   # tepi atas badan dan tepi bawah label, di tengah hadapan
SIN_ATAS, SIN_BAWAH = 0.097, 0.20  # kecondongan elips (lengkung baris) atas dan bawah

# Profil bayang terbakar: kecerahan jalur putih (baris 60-78) ikut jarak dari paksi.
L = img[60:78].mean(axis=(0, 2))
xs = np.arange(L.size)
s = np.abs(xs - CX) / R
ok = (s < 0.995)
sb = np.linspace(0, 1, 101)
prof = np.interp(sb, np.sort(s[ok]), L[ok][np.argsort(s[ok])])
prof = np.convolve(np.pad(prof, 4, mode='edge'), np.ones(9) / 9, mode='valid')
gain_lut = np.clip((prof.max() / prof) ** 0.85, 1.0, 1.5)

W = 1600                                  # separuh hadapan (180 darjah)
H = int(round(W * (Y_BAWAH - Y_ATAS) / (np.pi * R)))
th = -np.pi / 2 + (np.arange(W) + 0.5) / W * np.pi
h = (np.arange(H) + 0.5) / H
TH, HH = np.meshgrid(th, h)
r_eff = R - 1.5
map_x = CX + r_eff * np.sin(TH)
sinphi = SIN_ATAS + (SIN_BAWAH - SIN_ATAS) * HH
map_y = Y_ATAS + HH * (Y_BAWAH - Y_ATAS) - R * sinphi * (1 - np.cos(TH))
front = cv2.remap(img, map_x.astype(np.float32), map_y.astype(np.float32),
                  interpolation=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)

# Tampal piksel latar hitam di tepi (alur tin menjadikan siluet lebih sempit pada sesetengah baris).
lum = front.mean(axis=2)
sat = front.max(axis=2) - front.min(axis=2)
gelap = (lum < 200) & (sat < 28)   # kelabu gelap tanpa warna = latar, bukan label
tepi = int(W * 0.12)
for c in range(tepi, -1, -1):
    m = gelap[:, c]
    front[m, c] = front[m, c + 1]; gelap[m, c] = gelap[m, c + 1]
for c in range(W - tepi, W):
    m = gelap[:, c]
    front[m, c] = front[m, c - 1]; gelap[m, c] = gelap[m, c - 1]

gain = np.interp(np.abs(np.sin(TH)), sb, gain_lut)[..., None]
front = np.clip(front * gain, 0, 255)

blur = cv2.GaussianBlur(front, (0, 0), 1.6)
front = np.clip(front + 0.6 * (front - blur), 0, 255)

full = np.hstack([front, front[:, ::-1]])   # belakang = cermin hadapan (jarang nampak)
cv2.imwrite(out, full.astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 92])
print(out, full.shape[1], 'x', full.shape[0])
