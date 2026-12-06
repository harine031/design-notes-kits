"""見本 A2：A に「仕上げの決まり」5点を当てた版。乱数は固定。
python tools/make_fix.py  →  examples/out/A2_thumb_radio_fix.png

 1. 周辺減光を最後に画面全体へ（global_vignette）
 2. 生成りの面積を 20%以下に（ギザ面を小さく、角へ）
 3. 半透明の重なりを増やす（光束2枚、影を少し透かす、ギザ面にも影）
 4. 墨の小さな面（主役の足元の落ち影）
 5. 仕上げにごく弱いぼかし（0.6px）
"""
import os, sys, random
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tcp import *
from make import big_latin_vertical

HERE = os.path.dirname(os.path.abspath(__file__))


def make_A2():
    rng = random.Random(21)
    W, H = 1920, 1080
    c = Image.new("RGB", (W, H), TEAL)  # 地は単色。減光は最後に全体へ
    mic, micm = cutout(os.path.join(ART, "src_mic_toon.jpg"))
    s = 900 / mic.height
    mic = mic.resize((int(mic.width * s), int(mic.height * s)), Image.LANCZOS)
    micm = micm.resize(mic.size, Image.LANCZOS)
    mx, my = 820, 150
    # 光束 2枚（広く淡い／細く濃い）
    beam(c, (1180, 330), (1250, 470), (1930, -60), (1930, 640), alpha=0.32, edge_w=0)
    beam(c, (1185, 345), (1240, 450), (1930, 40), (1930, 470), alpha=0.42)
    # 大きな影：少し透かして光束と重ねる
    silhouette(c, micm, (560, 40), 1.25, color=SHADOW, alpha=0.88)
    # 柱とアウトライン縦文字
    pw = pillars(c)
    for x0, rot in [(pw - 40, 90), (W - pw - 120, -90)]:
        m = big_latin_vertical("LISTEN!!", 210, rot)
        o = outline_of(m, 3)
        fill(c, o, (246, 238, 236), 0.85, xy=(x0 - o.width // 2 + 60, (H - o.height) // 2))
    # 墨：主役の足元の落ち影
    fe = Image.new("L", (W, H), 0)
    ImageDraw.Draw(fe).ellipse([mx + 270, my + 805, mx + 640, my + 860], fill=255)
    fill(c, fe.filter(ImageFilter.GaussianBlur(6)), INK, 0.75)
    c.paste(mic, (mx, my), micm)
    bolt(c, [(980, 0), (1040, 90), (1000, 110), (1090, 230)])
    # 見出し：ギザ面を小さくして左上の角へ。暗いティールの影を落とす
    sh = Image.new("L", (W, H), 0)
    starburst(sh, 300, 200, 430, 300, 13, random.Random(4), depth=0.13, fill_c=255, line_w=0)
    shoff = Image.new("L", (W, H), 0); shoff.paste(sh, (22, 24))
    fill(c, shoff, SHADOW, 0.85)
    starburst(c, 300, 200, 430, 300, 13, random.Random(4), depth=0.13, line_w=4)
    l1 = jitter_text("眠れない夜", font(F_DELA, 112), rng)
    l2 = jitter_text("話そう。", font(F_DELA, 130), rng)
    stacked_text(c, l1, (95, 70), off=(9, 9), line_w=4)
    stacked_text(c, l2, (150, 210), off=(10, 10), line_w=4)
    for (x, y, r) in [(90, 400, 28), (140, 440, 18), (560, 400, 22)]:
        stamp(c, x, y, r, rng)
    # 欧文と番組名
    lat = text_mask("Talk to me,", font(F_MONT, 120))
    hard_shadow_text(c, lat, (pw + 30, 790), shadow=BRICK_DARK, off=(9, 9))
    sub = text_mask("深夜のお悩み相談ラジオ  #12", font(F_NOTO, 44, 700))
    fill(c, sub, CREAM, xy=(pw + 60, 950))
    # 仕上げ：全体に減光＋ごく弱いぼかし
    global_vignette(c, edge=0.78, soften=0.6)
    c.save(os.path.join(OUT, "A2_thumb_radio_fix.png"))


if __name__ == "__main__":
    make_A2(); print("ok")
