"""ワンカラー影絵グランジの合成部品。
画面を「0=生成りの白 / 1=黒 / 2=差し色」の3値のラベルで持ち、最後に色へ変える（中間色を作らない）。
作業は2倍の大きさで行い、最後に半分へ縮める。"""
import os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import gaussian_filter
from scipy import ndimage as ndi

S = 2
WHITE, BLACK = (0xE8, 0xE5, 0xE8), (0x0E, 0x0B, 0x0F)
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

F_ANTON = font_file('Anton-Regular.ttf')
F_DELA = font_file('DelaGothicOne-Regular.ttf')
F_NOTO = font_file('NotoSansJP-VF.ttf')
F_KILL = font_file('GN-KillGothic-U-KanaO.ttf', fallback='DelaGothicOne-Regular.ttf')   # GN-キルゴU（旧かな）。同梱していない

class Canvas:
    def __init__(self, w, h, accent, seed=1, ground=0):
        self.w, self.h = w * S, h * S
        self.accent = accent
        self.rng = np.random.default_rng(seed)
        self.lab = np.full((self.h, self.w), ground, dtype=np.uint8)
        self.boxes = []          # 読ませる文字の枠（点検用、出力サイズ）
    def paint(self, mask, c):
        self.lab[mask] = c
    # ---- 荒れ ----
    def noise(self, sy, sx):
        return gaussian_filter(self.rng.random((self.h, self.w), dtype=np.float32), (sy * S, sx * S))
    def low(self, sy, sx, frac):
        n = self.noise(sy, sx)
        return n < np.quantile(n[::4, ::4], frac)
    def rough(self, mask, r=2.0, k=0.9):
        """縁を欠けさせる"""
        b = gaussian_filter(mask.astype(np.float32), r * S)
        n = self.noise(1.2, 1.2); n = (n - n.mean()) / (n.std() + 1e-6)
        return (b + n * 0.12 * k) > 0.5
    def distress(self, mask, streak=0.22, speck=0.06, vertical=True, edge=True, sx=1.6, patch=None, chips=0, k=0.9):
        """かすれ：一方向の筋で抜く＋細かい点で抜く。
        patch を指定すると、画面のその割合の場所だけ荒らす（ほかはベタで残す）。chips は中くらいの欠け"""
        m = self.rough(mask, k=k) if edge else mask.copy()
        area = self.blob(45, patch) if patch else np.ones_like(m)
        if streak > 0:
            m &= ~((self.low(70, sx, streak) if vertical else self.low(sx, 70, streak)) & area)
            if patch is None: m &= ~self.low(9, 2.5 if vertical else 9, streak * 0.35)
        if chips > 0:
            m &= ~(self.low(4, 4, chips) & area)
        if speck > 0:
            m &= ~(self.low(1.3, 1.3, speck) & area)
        return m
    def despeckle(self, min_px=40):
        """細かい粒を消す（出力サイズで min_px 画素より小さい島を、まわりの色に戻す）"""
        small = np.zeros(self.lab.shape, bool)
        for c in (0, 1, 2):
            l, n = ndi.label(self.lab == c)
            if n == 0: continue
            sz = np.bincount(l.ravel()); sz[0] = 10 ** 9
            small |= (sz < min_px * S * S)[l]
        idx = ndi.distance_transform_edt(small, return_distances=False, return_indices=True)
        self.lab = self.lab[idx[0], idx[1]]
    def poly(self, pts):
        im = Image.new('L', (self.w, self.h), 0)
        ImageDraw.Draw(im).polygon([(x * S, y * S) for x, y in pts], fill=255)
        return np.asarray(im) > 127
    # ---- 形 ----
    def rect(self, x0, y0, x1, y1):
        m = np.zeros((self.h, self.w), bool)
        m[max(0, int(y0 * S)):max(0, int(y1 * S)), max(0, int(x0 * S)):max(0, int(x1 * S))] = True
        return m
    def brush_band(self, x0, y0, x1, y1, fray=0.16):
        """筆ではいた帯：両端がかすれ、中央はベタ"""
        yy, xx = np.mgrid[0:self.h, 0:self.w]
        x0, y0, x1, y1 = [v * S for v in (x0, y0, x1, y1)]
        L = x1 - x0
        d = np.minimum(xx - x0, x1 - xx) / (L * fray)          # 端からの距離（0〜1で端のかすれ域）
        n = self.noise(3.0, 110); n = (n - n.min()) / (n.max() - n.min())
        n2 = self.noise(5, 5); n2 = (n2 - n2.min()) / (n2.max() - n2.min())
        mid = (y0 + y1) / 2; half = (y1 - y0) / 2
        v = 1 - np.abs(yy - mid) / half                           # 上下：中央1、縁0
        keep = (d > 0) & (v > (n2 - 0.5) * 0.35) & ((d >= 1) | (n < np.clip(d, 0, 1) ** 0.7 * 0.95 + 0.12))
        tail = (d <= 0) & (d > -0.9) & (v > 0.15) & (n > 0.62 + (-d) * 0.3)   # 帯の外へ伸びる筋
        return keep | tail
    def stripes(self, angle=45, on=(8, 60), off=(10, 50)):
        yy, xx = np.mgrid[0:self.h, 0:self.w]
        a = math.radians(angle)
        u = (xx * math.cos(a) + yy * math.sin(a)).astype(np.int32)
        u -= u.min(); n = u.max() + 1
        lut = np.zeros(n, bool); p = 0; state = True
        while p < n:
            wdt = int(self.rng.integers(*(on if state else off)) * S)
            lut[p:p + wdt] = state; p += wdt; state = not state
        return lut[u]
    def blob(self, scale, frac):
        """大きな不定形の領域"""
        n = self.noise(scale, scale)
        return n > np.quantile(n[::4, ::4], 1 - frac)
    def scratches(self, n=40, vertical=True, lo=1, hi=4):
        im = Image.new('L', (self.w, self.h), 0); d = ImageDraw.Draw(im)
        for _ in range(n):
            if vertical:
                x = int(self.rng.integers(0, self.w)); y = int(self.rng.integers(-self.h // 2, self.h))
                d.line([(x, y), (x, y + int(self.rng.integers(self.h // 6, self.h)))], fill=255, width=int(self.rng.integers(lo, hi + 1)))
            else:
                y = int(self.rng.integers(0, self.h)); x = int(self.rng.integers(-self.w // 2, self.w))
                d.line([(x, y), (x + int(self.rng.integers(self.w // 6, self.w)), y)], fill=255, width=int(self.rng.integers(lo, hi + 1)))
        return np.asarray(im) > 127
    def splatter(self, cx, cy, spread, n=260, rmax=9):
        im = Image.new('L', (self.w, self.h), 0); d = ImageDraw.Draw(im)
        for _ in range(n):
            x = cx * S + self.rng.normal(0, spread * S); y = cy * S + self.rng.normal(0, spread * S * 0.6)
            r = min(rmax, 0.8 + self.rng.pareto(1.6)) * S * 0.6
            d.ellipse([x - r, y - r * self.rng.uniform(0.6, 1.2), x + r, y + r], fill=255)
        return np.asarray(im) > 127
    def glitch(self, bands=14, hmax=26, dmax=220, y0=0, y1=None):
        """版ずれ：横帯をずらす"""
        y1 = self.h if y1 is None else int(y1 * S)
        for _ in range(bands):
            y = int(self.rng.integers(int(y0 * S), y1)); hh = int(self.rng.integers(3, hmax) * S)
            dx = int(self.rng.integers(-dmax, dmax) * S)
            self.lab[y:y + hh] = np.roll(self.lab[y:y + hh], dx, axis=1)
    # ---- 文字 ----
    def _glyph(self, txt, font, px, var=None):
        f = ImageFont.truetype(font, int(px))
        if var: f.set_variation_by_name(var)
        l, t, r, b = f.getbbox(txt)
        im = Image.new('L', (r - l + 8, b - t + 8), 0)
        ImageDraw.Draw(im).text((4 - l, 4 - t), txt, font=f, fill=255)
        return im.crop(im.getbbox())
    def giant(self, txt, x, y, w, h, font=F_ANTON, flip=False, mirror=False):
        """巨大な文字を枠（出力サイズの座標、はみ出し可）いっぱいに引き伸ばす"""
        g = self._glyph(txt, font, 600).resize((int(w * S), int(h * S)), Image.LANCZOS)
        if flip: g = g.transpose(Image.FLIP_TOP_BOTTOM)
        if mirror: g = g.transpose(Image.FLIP_LEFT_RIGHT)
        im = Image.new('L', (self.w, self.h), 0); im.paste(g, (int(x * S), int(y * S)))
        return np.asarray(im) > 127
    def text(self, txt, x, y, px, font=F_NOTO, var='Black', anchor='l', track=0, name=None, sx=1.0):
        """読ませる文字。返り値は (mask, 枠)。anchor: l / c / r（x の意味）"""
        if track:
            f = ImageFont.truetype(font, int(px * S))
            if var: f.set_variation_by_name(var)
            adv = [f.getlength(ch) + track * S for ch in txt]; W = int(sum(adv)); asc, desc = f.getmetrics()
            g = Image.new('L', (W + 8, asc + desc + 8), 0); d = ImageDraw.Draw(g); cx = 0
            for ch, a in zip(txt, adv): d.text((cx, 0), ch, font=f, fill=255); cx += a
            g = g.crop(g.getbbox())
        else:
            g = self._glyph(txt, font, px * S, var)
        if sx != 1.0: g = g.resize((int(g.width * sx), g.height), Image.LANCZOS)   # 長体
        gx = int(x * S) - (g.width // 2 if anchor == 'c' else g.width if anchor == 'r' else 0); gy = int(y * S)
        im = Image.new('L', (self.w, self.h), 0); im.paste(g, (gx, gy))
        box = (gx / S, gy / S, (gx + g.width) / S, (gy + g.height) / S)
        if name: self.boxes.append((name, box))
        return np.asarray(im) > 127, box
    def text_smear(self, lines, x, y, px, lead=1.05, smear=50):
        """読めないほど重ねた文字の束"""
        m = np.zeros((self.h, self.w), bool)
        for i, ln in enumerate(lines):
            for k in range(3):
                mm, _ = self.text(ln, x + self.rng.integers(-30, 30), y + i * px * lead + self.rng.integers(-px // 4, px // 4), px, font=F_NOTO, var='Black')
                m |= mm
        out = m.copy(); yy = 0
        while yy < self.h:
            hh = int(self.rng.integers(2, 14) * S); d = int(self.rng.integers(0, smear) * S)
            for s in range(0, d, 3 * S): out[yy:yy + hh] |= np.roll(m[yy:yy + hh], s, axis=1)
            yy += hh
        return out
    # ---- 影絵 ----
    def silhouette(self, src, x, y, h, mirror=False, rot=0):
        """白地に黒の画像から影絵を取り出して置く（x,y は左上、h は高さ。出力サイズ）"""
        im = src if isinstance(src, Image.Image) else Image.open(src)
        g = im.convert('L').point(lambda v: 255 if v < 128 else 0)
        g = g.crop(g.getbbox())
        if mirror: g = g.transpose(Image.FLIP_LEFT_RIGHT)
        if rot: g = g.rotate(rot, expand=True, resample=Image.BICUBIC); g = g.crop(g.getbbox())
        g = g.resize((max(1, int(g.width * h * S / g.height)), int(h * S)), Image.LANCZOS)
        im2 = Image.new('L', (self.w, self.h), 0); im2.paste(g, (int(x * S), int(y * S)))
        return np.asarray(im2) > 127
    # ---- 出力 ----
    def render(self, path):
        pal = np.array([WHITE, BLACK, self.accent], dtype=np.uint8)
        im = Image.fromarray(pal[self.lab]).resize((self.w // S, self.h // S), Image.BOX)   # BOX：縮小で白より明るい画素を作らない
        im.save(path); return im
    def check_boxes(self, margin=24):
        W, H = self.w / S, self.h / S; bad = []
        for n, (x0, y0, x1, y1) in self.boxes:
            if x0 < margin or y0 < margin or x1 > W - margin or y1 > H - margin: bad.append((n, 'はみ出し'))
        for i in range(len(self.boxes)):
            for j in range(i + 1, len(self.boxes)):
                a, b = self.boxes[i][1], self.boxes[j][1]
                if a[0] < b[2] and b[0] < a[2] and a[1] < b[3] and b[1] < a[3]: bad.append((self.boxes[i][0] + '×' + self.boxes[j][0], '重なり'))
        return bad
    def text_contrast(self):
        """読ませる文字の枠の中で、文字（白）以外が黒である割合。帯から外れていないかの点検"""
        out = []
        for n, (x0, y0, x1, y1) in self.boxes:
            a = self.lab[int(y0 * S):int(y1 * S), int(x0 * S):int(x1 * S)]
            out.append((n, round(float((a == 1).mean() / max(1e-6, (a != 0).mean())), 3) if (a != 0).any() else 0))
        return out
