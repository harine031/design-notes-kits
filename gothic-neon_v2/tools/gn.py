# -*- coding: utf-8 -*-
"""ゴシックネオン（gothic-neon v2）の部品。Pillow + numpy だけで合成する。

光（ネオン・グロー）の部品が中心。lattice・ink・brush_streak・square_chain など黒地のゴシック用の部品も残しているが、
ゴシックの型は合格品が無く、このパッケージでは検証していない。"""
import os, math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
WF = 'C:/Windows/Fonts/'
UF = os.environ.get('LOCALAPPDATA', '') + '/Microsoft/Windows/Fonts/'

# ---- 色（元映像の測定値、analysis.md 2章） ----
BLACK = (7, 6, 8)          # 黒地 #070608
LATTICE = (62, 56, 59)     # 地紋の線（#443F40 を少し沈める）
SILVER = (186, 176, 180)   # 銀の飾り
MAGENTA = (150, 14, 122)   # インク（赤紫）
ULTRA = (22, 12, 150)      # インク（群青）
VIOLET = (140, 75, 213)    # モチーフの紫 #8C4BD5
NEON = (201, 101, 219)     # ネオンの光 #C965DB
CORE = (250, 247, 250)     # 光の芯 #FAF7FA


FONT_FILES = {
    'min_l': ['yuminl.ttf', 'YuMincho-Light.ttf'],
    'min_r': ['yumin.ttf', 'YuMincho-Regular.ttf'],
    'min_db': ['yumindb.ttf', 'YuMincho-Demibold.ttf'],
    'serif_vf': ['NotoSerifJP-VF.ttf', 'NotoSerifJP-VariableFont_wght.ttf'],
    'mont_l': ['montserrat-300.ttf', 'Montserrat-Light.ttf'],
    'mont_r': ['montserrat-regular.ttf', 'Montserrat-Regular.ttf'],
    'mont_m': ['montserrat-500.ttf', 'Montserrat-Medium.ttf'],
}
# 游明朝が無い環境では Noto Serif JP（同梱）で代える。見た目は少し変わる。
FALLBACK = {'min_l': ('serif_vf', 300), 'min_r': ('serif_vf', 400), 'min_db': ('serif_vf', 600)}
FONT_DIRS = [os.path.join(os.path.dirname(HERE), 'fonts'), WF, UF,
             '/Library/Fonts/', os.path.expanduser('~/Library/Fonts/'), '/usr/share/fonts/truetype/', os.path.expanduser('~/.fonts/')]


def _find(name):
    for d in FONT_DIRS:
        for f in FONT_FILES[name]:
            p = os.path.join(d, f)
            if os.path.isfile(p):
                return p
    return None


def font(name, size, weight=None):
    p = _find(name)
    if p is None and name in FALLBACK:
        alt, w = FALLBACK[name]
        print('[gn] %s が見つからないため Noto Serif JP で代える' % name)
        return font(alt, size, weight or w)
    if p is None:
        raise FileNotFoundError('フォントが見つからない: %s（fonts/README.md を参照）' % name)
    f = ImageFont.truetype(p, size)
    if weight is not None:
        try:
            f.set_variation_by_axes([weight])
        except Exception:
            pass
    return f


def rng(seed):
    random.seed(seed)
    return np.random.default_rng(seed)


def cover(im, w, h):
    s = max(w / im.width, h / im.height)
    im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    x = (im.width - w) // 2
    y = (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))


def tint_alpha(L_img, color, alpha_scale=1.0, invert=True):
    """白地の線画 → 色付きの RGBA（線が不透明）。"""
    a = np.asarray(L_img.convert('L')).astype(float)
    if invert:
        a = 255 - a
    a = np.clip((a - 25) * 1.25, 0, 255) * alpha_scale
    out = np.zeros(a.shape + (4,), np.uint8)
    out[..., :3] = color
    out[..., 3] = a.astype(np.uint8)
    return Image.fromarray(out, 'RGBA')


def paste_rgba(base, rgba, xy):
    base.alpha_composite(rgba, (int(xy[0]), int(xy[1])))


# ---- 地紋：円と菱形の格子（元の黒地の模様） ----
def lattice(w, h, cell=150, color=LATTICE, width=2, seed=1):
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = color + (255,)
    for gy in range(-1, h // cell + 2):
        for gx in range(-1, w // cell + 2):
            cx, cy = gx * cell + cell // 2, gy * cell + cell // 2
            for r, wd in ((cell * 0.30, width), (cell * 0.22, width), (cell * 0.12, 1)):
                d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=c, width=wd)
            r = cell * 0.07
            d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], fill=c)
            # 菱形の格子（隣のセルの中心をつなぐ斜線）
            d.line([(cx, cy - cell / 2), (cx + cell / 2, cy)], fill=c, width=width)
            d.line([(cx + cell / 2, cy), (cx, cy + cell / 2)], fill=c, width=width)
            # 縦横の区切り
            d.line([(cx - cell / 2, cy - cell / 2), (cx + cell / 2, cy - cell / 2)], fill=c, width=1)
            d.line([(cx - cell / 2, cy - cell / 2), (cx - cell / 2, cy + cell / 2)], fill=c, width=1)
    # 刷りむら：場所によって薄くする
    r = np.random.default_rng(seed)
    n = Image.fromarray((r.random((h // 40 + 1, w // 40 + 1)) * 255).astype(np.uint8)).resize((w, h), Image.BICUBIC)
    a = np.asarray(im)[..., 3].astype(float) * (0.45 + 0.55 * np.asarray(n) / 255)
    arr = np.asarray(im).copy()
    arr[..., 3] = a.astype(np.uint8)
    return Image.fromarray(arr, 'RGBA')


# ---- インクの飛び散り（大小差をつけ、場所を固める） ----
def ink(w, h, color, blobs, seed=0, grain=True):
    """blobs: [(cx, cy, scale)] 塊の中心。塊ごとに大きな面＋垂れ＋飛沫。"""
    r = np.random.default_rng(seed)
    m = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(m)
    for cx, cy, s in blobs:
        for _ in range(int(14 * s) + 4):
            rr = abs(r.normal(0, 1)) * 38 * s + 6
            x = cx + r.normal(0, 70 * s)
            y = cy + r.normal(0, 45 * s)
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=255)
        for _ in range(int(3 * s) + 1):  # 垂れ
            x = cx + r.normal(0, 80 * s)
            y = cy + r.normal(0, 20 * s)
            L = r.uniform(60, 220) * s
            wd = r.uniform(6, 14) * s
            d.rounded_rectangle((x - wd / 2, y, x + wd / 2, y + L), radius=wd / 2, fill=255)
            d.ellipse((x - wd, y + L - wd, x + wd, y + L + wd), fill=255)
        for _ in range(int(40 * s)):  # 飛沫（大きさに差）
            rr = r.pareto(2.2) * 3 * s + 1.5
            ang = r.uniform(0, 2 * math.pi)
            dist = r.uniform(80, 330) * s
            x = cx + math.cos(ang) * dist
            y = cy + math.sin(ang) * dist * 0.8
            d.ellipse((x - rr, y - rr, x + rr, y + rr), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(7)).point(lambda v: 255 if v > 110 else 0)
    a = np.asarray(m).astype(float) / 255
    if grain:  # インクのざらつき（元のインクは網点のような粒がある）
        g = r.random((h, w))
        a = a * (0.78 + 0.22 * (g > 0.35))
    out = np.zeros((h, w, 4), np.uint8)
    out[..., :3] = color
    out[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')


def brush_streak(w, h, color, p0, p1, width, seed=0):
    """斜めの刷毛の跡（縁がかすれる）。"""
    r = np.random.default_rng(seed)
    m = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(m)
    n = 40
    for i in range(n):
        t = i / (n - 1)
        x = p0[0] + (p1[0] - p0[0]) * t
        y = p0[1] + (p1[1] - p0[1]) * t
        wd = width * (0.4 + 0.6 * math.sin(math.pi * min(1, t * 1.15)))
        for k in range(6):
            off = r.normal(0, wd * 0.35)
            nx, ny = -(p1[1] - p0[1]), (p1[0] - p0[0])
            L = math.hypot(nx, ny)
            ox, oy = nx / L * off, ny / L * off
            rr = wd * r.uniform(0.15, 0.35)
            d.ellipse((x + ox - rr, y + oy - rr, x + ox + rr, y + oy + rr), fill=255)
    m = m.filter(ImageFilter.GaussianBlur(3)).point(lambda v: 255 if v > 100 else 0)
    out = np.zeros((h, w, 4), np.uint8)
    out[..., :3] = color
    out[..., 3] = np.asarray(m)
    return Image.fromarray(out, 'RGBA')


# ---- 小物 ----
def square_chain(n, size=46, color=SILVER):
    """縦に並ぶ小さな四角の飾り（元の右側の鎖）。"""
    im = Image.new('RGBA', (size + 4, n * size + (n - 1) * 6 + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = color + (210,)
    for i in range(n):
        y = i * (size + 6) + 2
        x = 2 if i % 2 == 0 else 2
        d.rectangle((x, y, x + size, y + size), outline=c, width=2)
        d.rectangle((x + 7, y + 7, x + size - 7, y + size - 7), outline=c, width=1)
        m = size / 2
        r = size * 0.16
        d.polygon([(x + m, y + m - r), (x + m + r, y + m), (x + m, y + m + r), (x + m - r, y + m)], outline=c)
    return im


def crescent(r, color=SILVER):
    im = Image.new('RGBA', (2 * r + 4, 2 * r + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((2, 2, 2 + 2 * r, 2 + 2 * r), fill=color + (230,))
    d.ellipse((2 + r * 0.55, 2 - r * 0.1, 2 + r * 0.55 + 2 * r, 2 - r * 0.1 + 2 * r), fill=(0, 0, 0, 0))
    return im


def glitch_bits(w, h, seed=0, color=(230, 225, 230)):
    """横長の細かい画素のちらつき（元の右下の帯）。"""
    r = np.random.default_rng(seed)
    a = np.zeros((h, w), float)
    for y in range(0, h, 4):
        x = 0
        while x < w:
            L = int(r.integers(3, 28))
            if r.random() < 0.45:
                a[y:y + int(r.integers(2, 5)), x:x + L] = r.uniform(0.4, 1)
            x += L + int(r.integers(2, 16))
    out = np.zeros((h, w, 4), np.uint8)
    out[..., :3] = color
    out[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')


# ---- 文字 ----
KANA = set('ぁあぃいぅうぇえぉおかがきぎくぐけげこごさざしじすずせぜそぞただちぢっつづてでとどなにぬねのはばぱひびぴふぶぷへべぺほぼぽまみむめもゃやゅゆょよらりるれろゎわをんァアィイゥウェエォオカガキギクグケゲコゴサザシジスズセゼソゾタダチヂッツヅテデトドナニヌネノハバパヒビピフブプヘベペホボポマミムメモャヤュユョヨラリルレロワヲンー、。・')


def lyric_text(text, size, color=(250, 248, 250), fname='min_r', kana_scale=0.82, underline=True, seed=0, tracking=0.02):
    """元の歌詞テロップ：漢字は大きく、かなは小さめ。下に途切れ途切れの線。"""
    r = np.random.default_rng(seed)
    fk = font(fname, size)
    fs = font(fname, int(size * kana_scale))
    asc = fk.getbbox('漢')[3]
    W = int(len(text) * size * 1.1) + 20
    H = int(size * 1.6)
    im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x = 4
    base = int(size * 1.05)
    for ch in text:
        f = fs if ch in KANA else fk
        b = f.getbbox(ch)
        d.text((x, base), ch, font=f, fill=color + (255,), anchor='ls')
        x += (b[2] - b[0]) + size * (0.03 if ch in KANA else 0.0) + size * tracking
        if ch == ' ' or ch == '　':
            x += size * 0.5
    x = int(x)
    if underline:
        y = base + int(size * 0.14)
        xx = 4
        while xx < x - 4:
            L = int(r.integers(int(size * 0.25), int(size * 1.2)))
            th = max(2, size // 22)
            d.rectangle((xx, y, min(xx + L, x - 4), y + th), fill=color + (235,))
            if r.random() < 0.5 and min(xx + L, x - 4) - 3 > xx + 3:  # 線の下に細い影の線（元は二重に見える）
                d.rectangle((xx + 3, y + th + 3, min(xx + L, x - 4) - 3, y + th + 3), fill=color + (120,))
            xx += L + int(r.integers(4, int(size * 0.3)))
    return im.crop((0, 0, x + 8, H))


def stretch_text(text, size, fname='serif_vf', weight=250, sy=1.25, vertical=False, color=(255, 255, 255)):
    """ネオン用：極細の明朝を縦に伸ばす。vertical=True で縦書き（1字ずつ下へ）。"""
    f = font(fname, size, weight)
    if not vertical:
        b = f.getbbox(text)
        im = Image.new('L', (b[2] + 20, b[3] + 20), 0)
        ImageDraw.Draw(im).text((10, 10), text, font=f, fill=255)
    else:
        step = int(size * 1.02)
        im = Image.new('L', (int(size * 1.3), step * len(text) + 40), 0)
        d = ImageDraw.Draw(im)
        for i, ch in enumerate(text):
            d.text((im.width // 2, 20 + i * step + size // 2), ch, font=f, fill=255, anchor='mm')
    im = im.resize((im.width, int(im.height * sy)), Image.LANCZOS)
    return im.crop(im.getbbox())


def neon(base, mask, xy, glow=NEON, core=CORE, strength=1.0):
    """白い芯＋紫の光（3段のぼかしをスクリーン合成）。"""
    w, h = base.size
    m = Image.new('L', (w, h), 0)
    m.paste(mask, (int(xy[0]), int(xy[1])))
    acc = np.asarray(base.convert('RGB')).astype(float) / 255
    for rad, k in ((60, 0.55), (22, 0.75), (7, 0.9)):
        g = np.asarray(m.filter(ImageFilter.GaussianBlur(rad))).astype(float) / 255 * k * strength * 1.6
        g = np.clip(g, 0, 1)[..., None] * (np.array(glow) / 255)
        acc = 1 - (1 - acc) * (1 - g)
    c = np.asarray(m.filter(ImageFilter.GaussianBlur(0.6))).astype(float)[..., None] / 255
    acc = acc * (1 - c) + c * (np.array(core) / 255)
    return Image.fromarray((np.clip(acc, 0, 1) * 255).astype(np.uint8)).convert('RGBA')


def screen_frame(w, h, inset=22, color=(255, 240, 255)):
    """画面の縁の細い二重枠と、角・辺の中央の印（元のネオン場面）。"""
    m = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(m)
    i = inset
    d.rectangle((i, i, w - i, h - i), outline=200, width=2)
    j = i + 9
    # 内側は辺の中央が途切れる
    gap = 0.12
    for (a, b) in (((j, j), (w - j, j)), ((j, h - j), (w - j, h - j))):
        L = b[0] - a[0]
        d.line([(a[0], a[1]), (a[0] + L * (0.5 - gap), a[1])], fill=255, width=3)
        d.line([(a[0] + L * (0.5 + gap), a[1]), (b[0], b[1])], fill=255, width=3)
    for x in (j, w - j):
        L = h - 2 * j
        d.line([(x, j), (x, j + L * (0.5 - gap))], fill=255, width=3)
        d.line([(x, j + L * (0.5 + gap)), (x, h - j)], fill=255, width=3)
    # 角の印
    for cx, cy, sx, sy in ((i, i, 1, 1), (w - i, i, -1, 1), (i, h - i, 1, -1), (w - i, h - i, -1, -1)):
        d.line([(cx, cy + sy * 26), (cx, cy), (cx + sx * 26, cy)], fill=255, width=5)
    # 左右の辺の中央に小さな菱形2つ
    for x in (i, w - i):
        for dy in (-8, 8):
            y = h // 2 + dy
            d.polygon([(x - 4, y), (x, y - 4), (x + 4, y), (x, y + 4)], fill=255)
    return m


def ring(w, h, cx, cy, r, width=3):
    m = Image.new('L', (w, h), 0)
    d = ImageDraw.Draw(m)
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=255, width=width)
    return m


# ---- 仕上げ ----
def chroma(im, px=4):
    """色ずれ：赤を右、青を左へ。中心から離れるほど強い。"""
    a = np.asarray(im.convert('RGB')).astype(float)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    rad = np.clip(np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)), 0, 1.4)[..., None]
    R = np.roll(a[..., 0], px, axis=1)
    B = np.roll(a[..., 2], -px, axis=1)
    out = a.copy()
    out[..., 0] = a[..., 0] * (1 - rad[..., 0]) + R * rad[..., 0]
    out[..., 2] = a[..., 2] * (1 - rad[..., 0]) + B * rad[..., 0]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def grain(im, amount=10, seed=0):
    r = np.random.default_rng(seed)
    a = np.asarray(im.convert('RGB')).astype(float)
    n = r.normal(0, amount, a.shape[:2])[..., None]
    return Image.fromarray(np.clip(a + n, 0, 255).astype(np.uint8))


def vignette(im, strength=0.45):
    a = np.asarray(im.convert('RGB')).astype(float)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w]
    d = np.hypot((xx - w / 2) / (w / 2), (yy - h / 2) / (h / 2)) / 1.414
    k = 1 - strength * np.clip(d, 0, 1) ** 1.8
    return Image.fromarray(np.clip(a * k[..., None], 0, 255).astype(np.uint8))


def text_boxes_ok(boxes, w, h):
    """読ませる文字の枠：画面からはみ出していないか、互いに重なっていないか。"""
    bad = []
    for n, (x0, y0, x1, y1) in boxes.items():
        if x0 < 0 or y0 < 0 or x1 > w or y1 > h:
            bad.append(('out', n))
    ks = list(boxes)
    for i in range(len(ks)):
        for j in range(i + 1, len(ks)):
            a, b = boxes[ks[i]], boxes[ks[j]]
            if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]:
                bad.append(('overlap', ks[i], ks[j]))
    return bad


def ink_asset(path, width, color, angle=0, flip=False, seed=0, height=None):
    """生成したインク（白地に黒）→ 色付きの RGBA。粒を足して、刷った紙のざらつきにする。"""
    im = Image.open(path).convert('L')
    if flip:
        im = ImageOps.mirror(im)
    h = height or round(im.height * width / im.width)
    im = im.resize((width, h), Image.LANCZOS)
    if angle:
        im = im.rotate(angle, expand=True, resample=Image.BICUBIC, fillcolor=255)
    a = np.clip((200 - np.asarray(im).astype(float)) / 150, 0, 1)
    r = np.random.default_rng(seed)
    g = Image.fromarray((r.random(a.shape) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))
    a = a * (0.80 + 0.20 * (np.asarray(g) / 255 > 0.45))
    out = np.zeros(a.shape + (4,), np.uint8)
    out[..., :3] = color
    out[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(out, 'RGBA')
