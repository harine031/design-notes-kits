"""ティールコミックの合成部品。Pillow + numpy。

色・寸法は STYLE.md に従う。基準は短い辺 1080px。違うサイズでは比で使う。
"""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

TEAL = (0x42, 0x7C, 0x8E)
TEAL_EDGE = (0x24, 0x63, 0x73)
SHADOW = (0x23, 0x50, 0x5F)
BRICK = (0x8A, 0x41, 0x38)
BRICK_DARK = (0x6A, 0x2E, 0x29)
CREAM = (0xED, 0xE2, 0xE0)
PINK = (0xD8, 0x6A, 0x8C)
INK = (0x25, 0x29, 0x2A)
CITY = [(0xB9, 0xD3, 0xDA), (0x81, 0xAE, 0xBB), (0x5B, 0x83, 0x91)]

import os
_KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ART = os.path.join(_KIT, 'examples', 'art')                      # 素材の絵
OUT = os.path.join(_KIT, 'examples', 'out')                      # 書き出し先
os.makedirs(OUT, exist_ok=True)
_FONT_DIRS = [os.path.join(_KIT, 'fonts'), os.path.join(os.environ.get('LOCALAPPDATA', ''), 'Microsoft', 'Windows', 'Fonts'),
              r'C:\Windows\Fonts', os.path.expanduser('~/Library/Fonts'), '/Library/Fonts', os.path.expanduser('~/.fonts'),
              '/usr/share/fonts/truetype', '/usr/local/share/fonts']


def font_file(name, fallback=None):
    """書体のファイルを fonts/ → OS の書体の場所の順に探す。無ければ fallback（同梱の書体）で代える。"""
    for d in _FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return p
    if fallback:
        print(f'[書体] {name} が無いので {fallback} で代える（見本と字形が変わる。fonts/README.md）')
        return font_file(fallback)
    raise SystemExit(f'書体 {name} が見つからない。fonts/README.md の入手先から入れて、fonts/ に置いて。')

F_DELA = font_file("DelaGothicOne-Regular.ttf")
F_MONT = font_file("montserrat-900.ttf")
F_NOTO = font_file("NotoSansJP-VF.ttf")


def font(path, size, weight=None):
    f = ImageFont.truetype(path, size)
    if weight is not None:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def vignette_bg(w, h, center=TEAL, edge=TEAL_EDGE, power=1.6):
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / math.sqrt(2)
    t = np.clip(r, 0, 1) ** power
    c = np.array(center, float); e = np.array(edge, float)
    a = c[None, None] * (1 - t[..., None]) + e[None, None] * t[..., None]
    return Image.fromarray(a.astype(np.uint8), "RGB")


def global_vignette(canvas, edge=0.80, power=1.7, soften=0.6):
    """仕上げ：画面全体（全部のレイヤー）に周辺減光をかけ、ごく弱くぼかす。
    元MVの柱は中央 (150,73,65) → 端 (130,58,46)、地は #427C8E → #246373。"""
    w, h = canvas.size
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2) / math.sqrt(2)
    k = 1 - (1 - edge) * np.clip(r, 0, 1) ** power
    a = np.asarray(canvas).astype(float) * k[..., None]
    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    if soften:
        out = out.filter(ImageFilter.GaussianBlur(soften))
    canvas.paste(out)


def fill(canvas, mask, color, alpha=1.0, xy=(0, 0)):
    """mask(L) の形に color を塗る。"""
    layer = Image.new("RGB", mask.size, color)
    m = mask if alpha >= 1 else mask.point(lambda v: int(v * alpha))
    canvas.paste(layer, xy, m)


def text_mask(text, f, pad=20):
    l, t, r, b = f.getbbox(text)
    m = Image.new("L", (r - l + pad * 2, b - t + pad * 2), 0)
    ImageDraw.Draw(m).text((pad - l, pad - t), text, font=f, fill=255)
    return m


def outline_of(mask, width):
    """塗りの形から、内側の輪郭線だけを取り出す。"""
    k = width * 2 + 1
    er = mask.filter(ImageFilter.MinFilter(k))
    return ImageChops.subtract(mask, er)


def grow(mask, width):
    k = width * 2 + 1
    return mask.filter(ImageFilter.MaxFilter(k))


def jitter_text(text, f, rng, rot=4.0, scale=0.08, gap=-0.02):
    """字ごとに少し大きさと傾きを変えて横に並べたマスク。"""
    chars = []
    for ch in text:
        s = 1 + rng.uniform(-scale, scale)
        ff = ImageFont.truetype(f.path, max(8, int(f.size * s)))
        m = text_mask(ch, ff, pad=10).rotate(rng.uniform(-rot, rot), resample=Image.BICUBIC, expand=True)
        chars.append(m)
    w = sum(m.width for m in chars) + int(f.size * gap) * (len(chars) - 1)
    h = max(m.height for m in chars)
    out = Image.new("L", (w, h), 0)
    x = 0
    for m in chars:
        out.paste(m, (x, (h - m.height) // 2), m)
        x += m.width + int(f.size * gap)
    return out


def vertical_mask(text, f, lead=0.98):
    """和文を縦に積む（約物は使わない前提）。"""
    ms = [text_mask(ch, f, pad=4) for ch in text]
    w = max(m.width for m in ms)
    step = int(f.size * lead)
    out = Image.new("L", (w, step * len(ms) + 8), 0)
    for i, m in enumerate(ms):
        out.paste(m, ((w - m.width) // 2, i * step), m)
    return out


def hard_shadow_text(canvas, mask, xy, face=CREAM, shadow=BRICK, off=(10, 10), outline=None, outline_w=0):
    """生成りの字＋右下へずらした硬い影。outline を付けると影ごと縁で囲む。"""
    x, y = xy
    if outline is not None and outline_w:
        both = Image.new("L", (mask.width + off[0], mask.height + off[1]), 0)
        both.paste(mask, (0, 0), mask)
        both.paste(mask, off, mask)
        fill(canvas, grow(both, outline_w), outline, xy=(x, y))
    fill(canvas, mask, shadow, xy=(x + off[0], y + off[1]))
    fill(canvas, mask, face, xy=(x, y))


def stacked_text(canvas, mask, xy, face=CREAM, line=BRICK, line_w=5, off=(12, 12), shadow_fill=None):
    """ギザ面の上の見出し：生成りの字を赤い縁で囲み、右下にずらした同じ形を重ねる（元MVのサビの文字）。"""
    x, y = xy
    sf = face if shadow_fill is None else shadow_fill
    fill(canvas, grow(mask, line_w), line, xy=(x + off[0], y + off[1]))
    fill(canvas, mask, sf, xy=(x + off[0], y + off[1]))
    fill(canvas, grow(mask, line_w), line, xy=(x, y))
    fill(canvas, mask, face, xy=(x, y))


def starburst(draw_or_canvas, cx, cy, rx, ry, n, rng, depth=0.12, fill_c=CREAM, line=BRICK, line_w=3, rot=0.0):
    pts = []
    for i in range(n * 2):
        a = rot + math.pi * i / n
        k = 1.0 if i % 2 == 0 else 1 - depth * rng.uniform(0.6, 1.4)
        k *= rng.uniform(0.96, 1.04)
        pts.append((cx + math.cos(a) * rx * k, cy + math.sin(a) * ry * k))
    d = ImageDraw.Draw(draw_or_canvas)
    d.polygon(pts, fill=fill_c)
    if line_w:
        d.line(pts + [pts[0]], fill=line, width=line_w, joint="curve")
    return pts


def stamp(canvas, cx, cy, r, rng, color=BRICK):
    starburst(canvas, cx, cy, r, r, 9, rng, depth=0.22, fill_c=color, line_w=0)


def beam(canvas, p_apex_a, p_apex_b, p_far_a, p_far_b, alpha=0.55, color=PINK, edge=(255, 245, 245), edge_w=4):
    """拡声器の口から広がる台形の光。半透明＋縁に白い反射線。"""
    w, h = canvas.size
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).polygon([p_apex_a, p_far_a, p_far_b, p_apex_b], fill=255)
    fill(canvas, m, color, alpha)
    e = Image.new("L", (w, h), 0)
    ImageDraw.Draw(e).line([p_apex_a, p_far_a], fill=255, width=edge_w)
    fill(canvas, e, edge, 0.75)


def sticker_outline(canvas, mask, xy, width=14, color=BRICK):
    """主役をステッカーのように切り抜く太い縁（元MVのサビのキャラの縁取り）。"""
    m = mask.point(lambda v: 255 if v > 110 else 0)
    big = Image.new("L", (m.width + width * 2, m.height + width * 2), 0)
    big.paste(m, (width, width))
    g = grow(big, width).filter(ImageFilter.GaussianBlur(1.0))
    fill(canvas, g, color, xy=(xy[0] - width, xy[1] - width))


def sound_arc(canvas, center, r_out, r_in, a0, a1, rng, alpha=0.55, color=PINK, strokes=5, spec=True):
    """音の広がりの弧：半透明の太い弧＋外側の筆のかすれ（細い平行線）＋白い反射の一筋。角度は度。"""
    w, h = canvas.size
    cx, cy = center
    m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m)
    d.pieslice([cx - r_out, cy - r_out, cx + r_out, cy + r_out], a0, a1, fill=255)
    d.pieslice([cx - r_in, cy - r_in, cx + r_in, cy + r_in], a0 - 1, a1 + 1, fill=0)
    fill(canvas, m.filter(ImageFilter.GaussianBlur(1.2)), color, alpha)
    # 筆のかすれ：外側に細い弧を数本、少しずつ角度と太さを変えて
    for i in range(strokes):
        rr = r_out + 10 + i * rng.randint(7, 12)
        s = Image.new("L", (w, h), 0)
        ImageDraw.Draw(s).arc([cx - rr, cy - rr, cx + rr, cy + rr], a0 + rng.uniform(2, 10), a1 - rng.uniform(5, 25), fill=255, width=rng.randint(3, 6))
        fill(canvas, s, color, min(1, alpha * rng.uniform(0.9, 1.4)))
    if spec:
        rs = (r_out + r_in) / 2 + (r_out - r_in) * 0.25
        s = Image.new("L", (w, h), 0)
        ImageDraw.Draw(s).arc([cx - rs, cy - rs, cx + rs, cy + rs], a0 + (a1 - a0) * 0.55, a0 + (a1 - a0) * 0.8, fill=255, width=5)
        fill(canvas, s.filter(ImageFilter.GaussianBlur(1.5)), (255, 240, 236), 0.7)


def sparks(canvas, pts, rng, color=CREAM):
    d = ImageDraw.Draw(canvas)
    for (x, y) in pts:
        r = rng.randint(3, 6)
        d.ellipse([x - r, y - r, x + r, y + r], fill=color)


def bolt(canvas, pts, color=(250, 244, 242), width=3, alpha=0.9):
    m = Image.new("L", canvas.size, 0)
    ImageDraw.Draw(m).line(pts, fill=255, width=width, joint="curve")
    fill(canvas, m, color, alpha)


def pillars(canvas, ratio=0.058, color=BRICK):
    w, h = canvas.size
    pw = int(round(w * ratio))
    d = ImageDraw.Draw(canvas)
    d.rectangle([0, 0, pw - 1, h], fill=color)
    d.rectangle([w - pw, 0, w, h], fill=color)
    return pw


def letterbox(canvas, ratio=0.124):
    w, h = canvas.size
    bh = int(round(min(w, h) * ratio))
    d = ImageDraw.Draw(canvas)
    d.rectangle([0, 0, w, bh - 1], fill=(0, 0, 0))
    d.rectangle([0, h - bh, w, h], fill=(0, 0, 0))
    return bh


def city(canvas, top, rng, colors=CITY):
    """下に水色の街。奥ほど淡く、手前ほど濃い。"""
    w, h = canvas.size
    d = ImageDraw.Draw(canvas)
    for li, c in enumerate(colors):
        base = top + (h - top) * (0.0 + 0.22 * li)
        x = -rng.randint(0, 60)
        while x < w:
            bw = rng.randint(50, 150)
            bh = rng.randint(int((h - top) * 0.15), int((h - top) * 0.55))
            y = int(base + rng.randint(0, 40) - bh * (0.6 - 0.15 * li))
            d.rectangle([x, y, x + bw, h], fill=c)
            if rng.random() < 0.35:
                d.rectangle([x + bw // 3, y - rng.randint(15, 50), x + bw // 3 + 10, y], fill=c)
            x += bw + rng.randint(-10, 8)


def cutout(path, key=TEAL, tol=38, feather=1):
    """平らな地の上の生成物を、地の色からの距離で切り抜く。"""
    im = Image.open(path).convert("RGB")
    a = np.asarray(im).astype(float)
    corner = np.median(np.concatenate([a[:20, :20].reshape(-1, 3), a[-20:, -20:].reshape(-1, 3)]), 0)
    dist = np.sqrt(((a - corner) ** 2).sum(2))
    m = Image.fromarray((np.clip((dist - tol) / 12, 0, 1) * 255).astype(np.uint8))
    m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(feather))
    return im, m


def silhouette(canvas, mask, xy, scale, color=SHADOW, alpha=1.0, rough=6):
    m = mask.resize((int(mask.width * scale), int(mask.height * scale)), Image.BILINEAR)
    m = m.point(lambda v: 255 if v > 100 else 0)
    if rough:
        m = m.filter(ImageFilter.MaxFilter(rough * 2 + 1)).filter(ImageFilter.GaussianBlur(1.2)).point(lambda v: 255 if v > 128 else 0)
    fill(canvas, m, color, alpha, xy=xy)


def frame_note(canvas, text, f, xy, color=CREAM, line_w=2, pad=14):
    """短い語を縦書きにして細い四角で囲む札。"""
    m = vertical_mask(text, f)
    x, y = xy
    d = ImageDraw.Draw(canvas)
    d.rectangle([x, y, x + m.width + pad * 2, y + m.height + pad * 2], outline=color, width=line_w)
    fill(canvas, m, color, xy=(x + pad, y + pad))
