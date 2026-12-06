"""ティールコミックの見本 A・B・C を描く。乱数は固定。
python tools/make.py  →  examples/out/A_thumb_radio.png・B_poster_club.png・C_sns_cleanup.png
"""
import os, sys, math, random
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tcp import *

HERE = os.path.dirname(os.path.abspath(__file__))


def big_latin_vertical(text, size, rot=90):
    m = text_mask(text, font(F_MONT, size), pad=10)
    return m.rotate(rot, expand=True)


# ---------------------------------------------------------------- A サムネ（柱の型・生成の小物）
def make_A():
    rng = random.Random(21)
    W, H = 1920, 1080
    c = vignette_bg(W, H)
    mic, micm = cutout(os.path.join(ART, "src_mic_toon.jpg"))
    # 小物は 1024 → 高さ 900 に
    s = 900 / mic.height
    mic = mic.resize((int(mic.width * s), int(mic.height * s)), Image.LANCZOS)
    micm = micm.resize(mic.size, Image.LANCZOS)
    mx, my = 820, 150
    # 光束（マイクの頭から右上へ）
    beam(c, (1180, 330), (1250, 470), (1930, 0), (1930, 520), alpha=0.5)
    # 大きな影（主役より大きく、左へずらす）
    silhouette(c, micm, (560, 40), 1.25, color=SHADOW)
    # 柱とアウトライン縦文字
    pw = pillars(c)
    for x0, rot in [(pw - 40, 90), (W - pw - 120, -90)]:
        m = big_latin_vertical("LISTEN!!", 210, rot)
        o = outline_of(m, 3)
        fill(c, o, (246, 238, 236), 0.9, xy=(x0 - o.width // 2 + 60, (H - o.height) // 2))
    # 主役
    c.paste(mic, (mx, my), micm)
    # 稲妻線
    bolt(c, [(980, 0), (1040, 90), (1000, 110), (1090, 230)])
    # 見出し：左上の角を覆うギザ面
    starburst(c, 330, 250, 600, 430, 13, rng, depth=0.13, line_w=4)
    f = font(F_DELA, 150)
    l1 = jitter_text("眠れない夜", f, rng)
    l2 = jitter_text("話そう。", font(F_DELA, 172), rng)
    stacked_text(c, l1, (130, 80), off=(12, 12))
    stacked_text(c, l2, (200, 265), off=(13, 13))
    for (x, y, r) in [(120, 470, 34), (175, 520, 22), (690, 470, 28)]:
        stamp(c, x, y, r, rng)
    # 右下：幅広欧文
    lat = text_mask("Talk to me,", font(F_MONT, 120))
    hard_shadow_text(c, lat, (pw + 30, 790), shadow=BRICK_DARK, off=(9, 9))
    # 番組名（小）
    sub = text_mask("深夜のお悩み相談ラジオ  #12", font(F_NOTO, 44, 700))
    fill(c, sub, CREAM, xy=(pw + 60, 950))
    c.save(os.path.join(OUT, "A_thumb_radio.png"))


# ---------------------------------------------------------------- B ポスター（帯の型・生成り地・スクリプトの小物）
def draw_flask(w, h):
    """トゥーン調の三角フラスコ（スクリプト）。RGB と マスクを返す。"""
    S = 2
    im = Image.new("RGB", (w * S, h * S), (0, 0, 0)); m = Image.new("L", im.size, 0)
    d = ImageDraw.Draw(im); dm = ImageDraw.Draw(m)
    W2, H2 = im.size
    neck_w, neck_h = W2 * 0.22, H2 * 0.34
    cx = W2 / 2
    body = [(cx - neck_w / 2, H2 * 0.04), (cx + neck_w / 2, H2 * 0.04), (cx + neck_w / 2, neck_h),
            (W2 * 0.96, H2 * 0.90), (W2 * 0.90, H2 * 0.97), (W2 * 0.10, H2 * 0.97), (W2 * 0.04, H2 * 0.90),
            (cx - neck_w / 2, neck_h)]
    dm.polygon(body, fill=255)
    rim = [cx - neck_w * 0.68, H2 * 0.0, cx + neck_w * 0.68, H2 * 0.06]
    dm.rounded_rectangle(rim, radius=12, fill=255)
    # ガラス（淡い2段）
    d.polygon(body, fill=(0xC9, 0xDE, 0xE2))
    d.polygon([(cx + neck_w / 2, H2 * 0.04), (cx + neck_w / 2, neck_h), (W2 * 0.96, H2 * 0.90), (W2 * 0.90, H2 * 0.97), (cx + W2 * 0.12, H2 * 0.97), (cx + neck_w * 0.1, neck_h), (cx + neck_w * 0.1, H2 * 0.04)], fill=(0xA4, 0xC4, 0xCC))
    # 液体（レンガ赤、3段）
    ly = H2 * 0.55
    k = (ly - neck_h) / (H2 * 0.90 - neck_h)
    lx0 = cx - neck_w / 2 - (cx - neck_w / 2 - W2 * 0.04) * k
    lx1 = cx + neck_w / 2 + (W2 * 0.96 - cx - neck_w / 2) * k
    liquid = [(lx0, ly), (lx1, ly), (W2 * 0.96, H2 * 0.90), (W2 * 0.90, H2 * 0.97), (W2 * 0.10, H2 * 0.97), (W2 * 0.04, H2 * 0.90)]
    d.polygon(liquid, fill=(0xA8, 0x47, 0x45))
    d.polygon([(cx + W2 * 0.05, ly), (lx1, ly), (W2 * 0.96, H2 * 0.90), (W2 * 0.90, H2 * 0.97), (cx + W2 * 0.20, H2 * 0.97)], fill=(0x86, 0x37, 0x36))
    d.polygon([(W2 * 0.62, H2 * 0.80), (W2 * 0.94, H2 * 0.90), (W2 * 0.90, H2 * 0.97), (W2 * 0.70, H2 * 0.97)], fill=(0x5E, 0x24, 0x25))
    d.ellipse([lx0 + 10, ly - 26, lx1 - 10, ly + 26], fill=(0xC2, 0x63, 0x5E))
    # 泡
    rng = random.Random(5)
    for _ in range(9):
        r = rng.randint(10, 34); x = rng.uniform(W2 * 0.25, W2 * 0.72); y = rng.uniform(ly + 60, H2 * 0.9)
        d.ellipse([x - r, y - r, x + r, y + r], outline=(0xF1, 0xD9, 0xD5), width=5)
    # 口の輪
    d.rounded_rectangle(rim, radius=12, fill=(0xB7, 0xD2, 0xD8), outline=(0x6A, 0x2E, 0x29), width=6)
    # 白い鋭いハイライト
    d.polygon([(cx - neck_w * 0.36, H2 * 0.08), (cx - neck_w * 0.22, H2 * 0.08), (cx - neck_w * 0.22, neck_h * 1.02), (W2 * 0.24, H2 * 0.70), (W2 * 0.17, H2 * 0.74), (cx - neck_w * 0.36, neck_h)], fill=(0xF8, 0xF2, 0xF0))
    # 赤い細い縁
    d.line(body + [body[0]], fill=(0x6A, 0x2E, 0x29), width=7, joint="curve")
    im = im.resize((w, h), Image.LANCZOS); m = m.resize((w, h), Image.LANCZOS)
    return im, m


def make_B():
    rng = random.Random(7)
    W, H = 1080, 1350
    c = vignette_bg(W, H, center=(0xEF, 0xE5, 0xE2), edge=(0xDC, 0xD0, 0xCD), power=2.2)
    # 背景の巨大アウトライン英字（赤の細線、2段、端で切る）
    for i, (txt, y) in enumerate([("JOIN", 120), ("US!!", 520)]):
        m = text_mask(txt, font(F_MONT, 470), pad=10)
        o = outline_of(m, 3)
        fill(c, o, BRICK, 0.85, xy=(-60 + i * 140, y))
    # 街
    city(c, 900, rng)
    # 大きな影（フラスコの影、ティール）
    fl, flm = draw_flask(480, 590)
    silhouette(c, flm, (110, 300), 1.45, color=TEAL, rough=4)
    # 主役
    c.paste(fl, (310, 490), flm)
    # 小さなギザ（泡のはじけ）
    starburst(c, 660, 420, 62, 62, 11, rng, depth=0.18, line_w=3)
    stamp(c, 610, 500, 20, rng)
    # 縦書きの見出し（赤、ティールの硬い影）
    tf = font(F_DELA, 150)
    tm = vertical_mask("部員募集", tf)
    hard_shadow_text(c, tm, (W - tm.width - 70, 250), face=BRICK, shadow=SHADOW, off=(10, 10))
    sub = vertical_mask("科学部", font(F_NOTO, 58, 900))
    fill(c, sub, BRICK, xy=(W - tm.width - 70 - sub.width - 30, 270))
    # 下の情報（街の手前の濃い色の上に生成り）
    info = text_mask("毎週 水・金 16:00〜  理科室  見学自由", font(F_NOTO, 38, 700))
    bh = int(round(1080 * 0.124))
    fill(c, info, CREAM, xy=((W - info.width) // 2, H - bh - info.height - 30))
    # 上下の帯
    letterbox(c)
    c.save(os.path.join(OUT, "B_poster_club.png"))


# ---------------------------------------------------------------- C SNS（柱の型・文字と図形だけ）
def make_C():
    rng = random.Random(33)
    W, H = 1080, 1080
    c = vignette_bg(W, H)
    # 光束（左下から右上へ）
    beam(c, (60, 1000), (200, 1080), (1080, 120), (1080, 520), alpha=0.5)
    pw = pillars(c)
    # 左：赤ベタの縦組み英字
    m = big_latin_vertical("COME ON!!", 270, 90)
    fill(c, m, BRICK, xy=(pw - 30, (H - m.height) // 2))
    # 中央右：大きなギザ面の影 → ギザ面
    sh = Image.new("RGB", (W, H)); shm = Image.new("L", (W, H), 0)
    starburst(shm, 690, 470, 380, 300, 14, random.Random(2), depth=0.12, fill_c=255, line_w=0)
    fill(c, shm, SHADOW, xy=(30, 34))
    starburst(c, 690, 470, 380, 300, 14, random.Random(2), depth=0.12, line_w=4)
    t = jitter_text("集まれ！", font(F_DELA, 160), rng)
    stacked_text(c, t, (690 - t.width // 2 - 6, 470 - t.height // 2 - 26), off=(12, 12))
    for (x, y, r) in [(420, 300, 26), (960, 640, 30), (918, 690, 18)]:
        stamp(c, x, y, r, rng)
    # 欧文と情報
    lat = text_mask("Clean Up Day", font(F_MONT, 92))
    hard_shadow_text(c, lat, (W - pw - lat.width - 16, 800), shadow=BRICK_DARK, off=(7, 7))
    info = text_mask("12.14 SAT 9:00  川沿い公園 集合", font(F_NOTO, 38, 700))
    fill(c, info, CREAM, xy=(W - pw - info.width - 24, 930))
    # 札
    frame_note(c, "軍手あり", font(F_NOTO, 30, 700), (560, 26))
    # 稲妻線
    bolt(c, [(380, 0), (440, 150), (400, 170), (500, 330)])
    c.save(os.path.join(OUT, "C_sns_cleanup.png"))


if __name__ == "__main__":
    make_A(); make_B(); make_C(); print("ok")
