"""見本 D：SNS「忘れ物の傘、預かってます」（1080x1350、柱の型、生成の小物）。
「仕上げの決まり」5点を最初から当てる。乱数は固定。  python tools/make_umbrella.py → examples/out/D_sns_umbrella.png
"""
import os, sys, random
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from tcp import *


def main():
    rng = random.Random(41)
    W, H = 1080, 1350
    c = Image.new("RGB", (W, H), TEAL)                      # 地は単色（減光は最後に全体へ：決まり1）
    # 背景の巨大アウトライン英字（白の細線、2段、端で切る）
    for i, (txt, y) in enumerate([("FOUND", 300), ("FOUND", 690)]):
        m = text_mask(txt, font(F_MONT, 400), pad=10)
        o = outline_of(m, 3)
        fill(c, o, (246, 238, 236), 0.55, xy=(-120 - i * 260, y))
    # 主役
    um, umm = cutout(os.path.join(ART, "src_umbrella_toon.jpg"), tol=30)
    s = 930 / um.height
    um = um.resize((int(um.width * s), int(um.height * s)), Image.LANCZOS); umm = umm.resize(um.size, Image.LANCZOS)
    ux, uy = 390, 120
    bb = umm.point(lambda v: 255 if v > 128 else 0).getbbox()
    low = umm.crop((0, bb[3] - 40, um.width, bb[3])).getbbox()  # 一番下（持ち手）の横位置
    # 光：右上からのスポット 2枚重ね（決まり3）
    beam(c, (W, 0), (W, 140), (330, 1150), (900, 1250), alpha=0.28, edge_w=0)
    beam(c, (W, 20), (W, 110), (480, 1120), (800, 1180), alpha=0.38)
    # 大きな影：少し透かす（決まり3）
    silhouette(c, umm, (ux - 200, uy - 20), 1.04, color=SHADOW, alpha=0.88)
    pw = pillars(c)
    # 墨：持ち手の下の小さな落ち影（決まり4）
    fe = Image.new("L", (W, H), 0)
    fx = ux + (low[0] + low[2]) // 2; fy = uy + bb[3]
    ImageDraw.Draw(fe).ellipse([fx - 170, fy - 22, fx + 150, fy + 20], fill=255)
    fill(c, fe.filter(ImageFilter.GaussianBlur(5)), INK, 0.85)
    c.paste(um, (ux, uy), umm)
    bolt(c, [(W - pw, 560), (900, 640), (930, 660), (820, 760)])
    # 欧文（左上）
    lat = text_mask("Is this", font(F_MONT, 104)); lat2 = text_mask("yours?", font(F_MONT, 104))
    hard_shadow_text(c, lat, (pw + 22, 60), shadow=INK, off=(8, 8))
    hard_shadow_text(c, lat2, (pw + 22, 175), shadow=INK, off=(8, 8))
    # 見出し：小さなギザ面を左下の角へ（生成り20%以下：決まり2）
    sh = Image.new("L", (W, H), 0)
    starburst(sh, 290, 1170, 375, 190, 13, random.Random(6), depth=0.13, fill_c=255, line_w=0)
    off = Image.new("L", (W, H), 0); off.paste(sh, (20, 22)); fill(c, off, SHADOW, 0.85)
    starburst(c, 290, 1170, 375, 190, 13, random.Random(6), depth=0.13, line_w=4)
    l1 = jitter_text("忘れ物の傘", font(F_DELA, 74), rng)
    l2 = jitter_text("預かってます", font(F_DELA, 66), rng)
    stacked_text(c, l1, (90, 1075), off=(7, 7), line_w=4)
    stacked_text(c, l2, (104, 1170), off=(7, 7), line_w=4)
    for (x, y, r) in [(110, 1010, 20), (150, 1045, 13)]:
        stamp(c, x, y, r, rng)
    info = vertical_mask("当店レジで保管中", font(F_NOTO, 34, 700))
    fill(c, info, CREAM, xy=(W - pw - info.width - 24, 90))
    d2 = vertical_mask("十二月二十日まで", font(F_NOTO, 28, 700))
    fill(c, d2, CREAM, 0.9, xy=(W - pw - info.width - d2.width - 40, 90))
    global_vignette(c, edge=0.78, soften=0.6)              # 決まり1・5
    c.save(os.path.join(OUT, "D_sns_umbrella.png"))


if __name__ == "__main__":
    main(); print("ok")
