"""見本05の主役の絵：画像生成なしで、レコード盤・ジャケット・木箱のレコードを Pillow+numpy だけで描く

使い方: python 05_draw_vinyl.py 05_main_vinyl.jpg
別の題材を描くときの書き方の例。単体ではフラットに見えるので、必ず円形窓に入れて額縁・網点と合わせる。
"""
import sys, os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools"))
import bvp

S = 1600
THEME = np.array([0x1B, 0xA6, 0xA0], float)
rng = np.random.default_rng(5); random.seed(5)
yy, xx = np.mgrid[0:S, 0:S].astype(float)

# ---- 背景：暗い壁（縦のグラデーション＋低周波のむら＋細かい粒） ----
low = Image.fromarray((rng.random((40, 40)) * 255).astype(np.uint8)).resize((S, S), Image.BICUBIC)
low = np.asarray(low.filter(ImageFilter.GaussianBlur(30)), float) / 255
bg = 30 + 26 * (1 - yy / S) + 18 * (low - 0.5) + rng.normal(0, 3, (S, S))
img = np.stack([bg * 0.92, bg * 0.98, bg * 1.06], -1)
# 左上からの光だまり
spot = np.exp(-(((xx - 300) / 700) ** 2 + ((yy - 250) / 600) ** 2))
img += spot[..., None] * np.array([40, 46, 50])
can = Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).convert("RGBA")
d = ImageDraw.Draw(can)

# ---- 奥：木箱に立てたレコードの背（左下） ----
crate_top = 1080
for i in range(34):
    x0 = -20 + i * 26 + random.randint(-3, 3)
    w = random.randint(18, 30)
    h = random.randint(380, 470)
    tone = random.choice([(58, 60, 66), (84, 86, 92), (120, 122, 128), (40, 41, 46), tuple(int(v) for v in THEME * 0.8), (160, 158, 162)])
    top = crate_top - h + 470 - random.randint(0, 40)
    sp = Image.new("RGBA", (w, h), tone + (255,))
    g = np.linspace(1.15, 0.55, w)[None, :, None] * np.ones((h, 1, 1))
    a = np.asarray(sp, float); a[..., :3] *= g
    sp = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    sd = ImageDraw.Draw(sp)
    for k in range(random.randint(1, 3)):  # 背の帯・文字のかわりの線
        yk = random.randint(30, h - 60); sd.rectangle([2, yk, w - 3, yk + random.randint(4, 14)], fill=(220, 216, 210, 200))
    sd.line([(0, 0), (0, h)], fill=(10, 10, 12, 255), width=2)
    can.alpha_composite(sp.rotate(random.uniform(-6, 4), expand=True, resample=Image.BICUBIC), (x0, top))
# 木箱の前板
box = Image.new("RGBA", (900, 330), (0, 0, 0, 0)); bd = ImageDraw.Draw(box)
wood = 90 + 30 * np.sin(np.linspace(0, 60, 900))[None, :] * np.sin(np.linspace(0, 7, 330))[:, None] + rng.normal(0, 8, (330, 900))
wa = np.stack([wood * 0.95, wood * 0.72, wood * 0.52, np.full_like(wood, 255)], -1)
box = Image.fromarray(np.clip(wa, 0, 255).astype(np.uint8), "RGBA"); bd = ImageDraw.Draw(box)
for yk in range(0, 330, 110): bd.line([(0, yk), (900, yk)], fill=(20, 14, 10, 255), width=5)
bd.rectangle([0, 0, 899, 329], outline=(11, 10, 12, 255), width=8)
bd.rectangle([60, 120, 330, 200], fill=(222, 214, 196, 255), outline=(11, 10, 12, 255), width=5)  # 値札
bd.text((86, 128), "¥300", font=bvp.font("black", 58), fill=(11, 10, 12, 255))
can.alpha_composite(box, (-40, 1330))

# ---- 中景：ジャケット（右上、少し傾ける） ----
J = 900
jk = np.zeros((J, J, 3), float)
jy, jx = np.mgrid[0:J, 0:J].astype(float)
jk[:] = np.array([218, 212, 200])
stripe = ((jx + jy * 0.35) // 70 % 2 == 0)
jk[stripe] = THEME
jk[(jy > 560)] = np.array([24, 23, 27])
jk *= (1.08 - 0.35 * (jx + jy) / (2 * J))[..., None]
jk += rng.normal(0, 5, (J, J, 1))
jim = Image.fromarray(np.clip(jk, 0, 255).astype(np.uint8)).convert("RGBA"); jd = ImageDraw.Draw(jim)
for y in range(600, 860, 22):  # 下部の網点グラデーション
    for x in range(20, J - 20, 22):
        r = 2 + 8 * (y - 600) / 260 * (0.5 + 0.5 * math.sin(x / 90))
        jd.ellipse([x - r, y - r, x + r, y + r], fill=tuple(int(v) for v in THEME) + (255,))
jd.text((48, 600), "B-SIDE", font=bvp.font("black", 120), fill=(236, 232, 226, 255))
jd.rectangle([0, 0, J - 1, J - 1], outline=(11, 10, 12, 255), width=10)
jsh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
jrot = jim.rotate(-9, expand=True, resample=Image.BICUBIC)
ImageDraw.Draw(jsh).rectangle([760, 60, 760 + jrot.width - 60, 60 + jrot.height - 60], fill=(0, 0, 0, 150))
can.alpha_composite(jsh.filter(ImageFilter.GaussianBlur(30)))
can.alpha_composite(jrot, (700, -60))

# ---- 主役：レコード盤（溝・反射・ラベル） ----
CX, CY, R = 760, 860, 640
dx, dy = xx - CX, yy - CY
r = np.hypot(dx, dy); th = np.arctan2(dy, dx)
disc = r <= R
grooves = 0.5 + 0.5 * np.sin(r * 2 * math.pi / 3.1)
tracks = np.ones_like(r)
for tr in [300, 360, 445, 520, 585]:  # 曲間の溝のない帯（少し明るい）
    tracks += 0.9 * np.exp(-((r - tr) / 3.5) ** 2)
base = 13 + 7 * grooves * (r > 228) * (r < R - 14)
# 異方性の反射：光源方向（左上）とその反対側に十字の光
L = -2.3
sheen = np.exp(-((np.angle(np.exp(1j * 2 * (th - L)))) / 0.42) ** 2)
sheen2 = 0.45 * np.exp(-((np.angle(np.exp(1j * 2 * (th - L - 1.2)))) / 0.25) ** 2)
lum = base + (sheen * 120 + sheen2 * 70) * (0.55 + 0.45 * grooves) * tracks * (r > 228)
rim = np.exp(-((r - (R - 6)) / 5) ** 2) * (70 + 90 * sheen)
lum += rim
col = np.stack([lum * 0.93, lum * 0.98, lum * 1.08], -1)
col += (sheen[..., None] * np.array([0, 18, 16])) * (r > 228)[..., None]  # 反射にわずかなテーマ色
# ラベル
lab = r <= 225
lt = THEME * (1.1 - 0.4 * (dx + dy + 450) / 900)[..., None] + rng.normal(0, 4, (S, S, 1))
col[lab] = lt[lab]
ring = (np.abs(r - 190) < 3) | (np.abs(r - 150) < 1.5)
col[ring & lab] = np.array([236, 232, 226])
hole = r <= 16
col[hole] = np.array([10, 9, 11])
alpha = np.where(disc, 255, 0).astype(np.uint8)
dimg = Image.fromarray(np.dstack([np.clip(col, 0, 255).astype(np.uint8), alpha]), "RGBA")
dd = ImageDraw.Draw(dimg)
f1 = bvp.font("black", 54); f2 = bvp.font("thin", 30)
for txt, f, yo in [("DIG DAY", f1, -110), ("SIDE A  ·  33 1/3 RPM", f2, 60), ("STEREO", f2, 100)]:
    bb = dd.textbbox((0, 0), txt, font=f); dd.text((CX - (bb[2] - bb[0]) / 2, CY + yo), txt, font=f, fill=(236, 232, 226, 255))
# 落ち影 → 盤
sh = Image.new("RGBA", (S, S), (0, 0, 0, 0))
ImageDraw.Draw(sh).ellipse([CX - R + 40, CY - R + 50, CX + R + 40, CY + R + 50], fill=(0, 0, 0, 190))
can.alpha_composite(sh.filter(ImageFilter.GaussianBlur(36)))
can.alpha_composite(dimg)
ImageDraw.Draw(can).ellipse([CX - R, CY - R, CX + R, CY + R], outline=(11, 10, 12, 255), width=6)

# ---- トーンアーム（右） ----
arm = ImageDraw.Draw(can)
px, py = 1450, 330
arm.ellipse([px - 90, py - 90, px + 90, py + 90], fill=(70, 72, 78, 255), outline=(11, 10, 12, 255), width=6)
arm.ellipse([px - 50, py - 50, px + 50, py + 50], fill=(150, 152, 158, 255), outline=(11, 10, 12, 255), width=4)
pts = [(px, py), (1340, 900), (1215, 1080)]
arm.line(pts, fill=(11, 10, 12, 255), width=34, joint="curve")
arm.line(pts, fill=(190, 192, 198, 255), width=22, joint="curve")
arm.line([(p[0] - 5, p[1]) for p in pts], fill=(240, 238, 236, 255), width=5, joint="curve")
arm.polygon([(1180, 1050), (1260, 1075), (1235, 1150), (1160, 1125)], fill=(40, 41, 46, 255), outline=(11, 10, 12, 255))

# ---- 光の粒と全体の質感 ----
a = np.asarray(can.convert("RGB"), float)
a += rng.normal(0, 4, a.shape[:2])[..., None]
out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
out.save(sys.argv[1], quality=94)
print("saved", out.size)
