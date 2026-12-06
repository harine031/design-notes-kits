# -*- coding: utf-8 -*-
"""ゴシックネオン（v2）：設定ファイル（JSON）から画像を作る。

    python tools/render.py examples/01_poster_neon_purple.json            # 設定の "output" へ保存
    python tools/render.py my_design.json out.png                         # 保存先を指定

型（"layout"）は2つ：
- "neon"     ：明るい背景に、極細の明朝を縦に伸ばした題が白く光る（ポスター向き）
- "corridor" ：暗い回廊の奥が光り、光るモチーフ（蝶・花びら・羽など）が舞う。字間を空けた欧文の題（SNS・締め向き）
光の色は "palette" に名前（purple / cyan / gold / crimson）か、色の辞書で指定する。
画像の素材パスは、設定ファイルのある場所からの相対パス。
主役の線画は "motif"（白地に黒の銅版画。蝶に限らない）。neon では "motifs" の位置に置き、corridor では輪郭から光る粒を作る。
v1 の設定（"butterfly" / "butterflies"）もそのまま読める。
"""
import sys, os, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageChops

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gn import (font, rng, cover, tint_alpha, stretch_text, neon, screen_frame, ring, chroma, grain, vignette,
                lyric_text, text_boxes_ok)

# 光の色の組。neon と corridor で使う色が少し違う。
PALETTES = {
    'purple': {
        'neon': dict(tint=[1.05, 0.48, 1.15], haze=[0.85, 0.55, 0.92], glow=[201, 101, 219], motif=[120, 60, 200],
                     band=[16, 6, 22], text=[240, 225, 245], lyric=[250, 248, 250]),
        'corridor': dict(tint=[0.62, 0.20, 1.0], core=[0.95, 0.85, 0.98], glow=[201, 101, 219], particle_glow=[190, 120, 255],
                         title_glow=[215, 130, 240], ornament_glow=[201, 101, 219], band=[12, 4, 20], sub=[250, 238, 252],
                         date=[238, 226, 248]),
    },
    'cyan': {
        'neon': dict(tint=[0.30, 0.95, 1.18], haze=[0.50, 0.85, 0.95], glow=[80, 205, 240], motif=[30, 110, 190],
                     band=[4, 14, 22], text=[225, 242, 248], lyric=[225, 242, 248]),
        'corridor': dict(tint=[0.12, 0.72, 1.0], core=[0.85, 0.97, 1.0], glow=[80, 205, 240], particle_glow=[110, 215, 255],
                         title_glow=[130, 225, 250], ornament_glow=[130, 225, 250], band=[4, 14, 22], sub=[225, 242, 248],
                         date=[225, 242, 248]),
    },
    'gold': {
        'neon': dict(tint=[1.22, 0.74, 0.28], haze=[0.95, 0.75, 0.45], glow=[245, 170, 70], motif=[170, 95, 30],
                     band=[20, 12, 4], text=[248, 238, 220], lyric=[248, 238, 220]),
        'corridor': dict(tint=[1.0, 0.56, 0.14], core=[1.0, 0.93, 0.80], glow=[245, 170, 70], particle_glow=[255, 190, 100],
                         title_glow=[255, 200, 120], ornament_glow=[255, 200, 120], band=[20, 12, 4], sub=[248, 238, 220],
                         date=[248, 238, 220]),
    },
    'crimson': {
        'neon': dict(tint=[1.22, 0.24, 0.36], haze=[0.95, 0.45, 0.52], glow=[240, 70, 105], motif=[165, 20, 60],
                     band=[22, 4, 8], text=[248, 228, 232], lyric=[248, 228, 232]),
        'corridor': dict(tint=[1.0, 0.12, 0.26], core=[1.0, 0.85, 0.88], glow=[240, 70, 105], particle_glow=[255, 100, 130],
                         title_glow=[255, 125, 150], ornament_glow=[255, 125, 150], band=[22, 4, 8], sub=[248, 228, 232],
                         date=[248, 228, 232]),
    },
}


def T(c):
    return tuple(int(v) for v in c)


def palette(cfg):
    p = cfg.get('palette', 'purple')
    base = dict(PALETTES[p][cfg['layout']]) if isinstance(p, str) else {}
    if isinstance(p, dict):
        base.update(p)
    base.update(cfg.get('palette_override', {}))
    return base


def load(cfg, key):
    return Image.open(os.path.join(cfg['_dir'], cfg[key]))


def motif_line(cfg):
    key = 'motif' if 'motif' in cfg else 'butterfly'  # v1 の設定名も読む
    bf = load(cfg, key).convert('L')
    c = cfg.get('motif_crop', cfg.get('butterfly_crop', [8, 8, 12, 8]))
    return bf.crop((c[0], c[1], bf.width - c[2], bf.height - c[3]))


def footer_band(im, color, height, alpha, ramp):
    W, H = im.size
    band = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    bd = ImageDraw.Draw(band)
    for i in range(height):
        bd.line([(0, H - height + i), (W, H - height + i)], fill=T(color) + (int(alpha * min(1, i / ramp)),))
    im.alpha_composite(band)


# ======================= neon =======================
def render_neon(cfg, boxes):
    P = palette(cfg)
    W, H = cfg['size']
    bg = cover(load(cfg, 'background').convert('RGB'), W, H).filter(ImageFilter.GaussianBlur(cfg.get('bg_blur', 4)))
    a = np.asarray(bg).astype(float) / 255
    lum = a.mean(2, keepdims=True)
    keep = cfg.get('bg_keep_source_color', False)  # 合格した紫の見本だけ true（元画像の色を 25% 残す）
    a = np.clip(lum ** 0.8 * np.array(P['tint']) * 1.5 + (a if keep else lum) * 0.25, 0, 1)
    hz = cfg.get('haze', {})
    yy, xx = np.mgrid[0:H, 0:W]
    haze = np.exp(-(((xx - W * hz.get('cx', 0.62)) / hz.get('rx', 520)) ** 2 + ((yy - H * hz.get('cy', 0.42)) / hz.get('ry', 620)) ** 2))[..., None]
    a = 1 - (1 - a) * (1 - haze * np.array(P['haze']) * hz.get('amount', 0.55))
    im = Image.fromarray((a * 255).astype(np.uint8)).convert('RGBA')
    glow = T(P['glow'])
    for cx, cy, r in cfg.get('rings', []):
        im = neon(im, ring(W, H, cx, cy, r, cfg.get('ring_width', 2)), (0, 0), glow=glow, strength=cfg.get('ring_strength', 0.45))
    places = cfg.get('motifs', cfg.get('butterflies'))
    if places:
        bf = motif_line(cfg)
        for (x, y, s, ang) in places:
            b = bf.resize((s, s), Image.LANCZOS).rotate(ang, resample=Image.BICUBIC, fillcolor=255)
            g = Image.new('RGBA', (W, H), (0, 0, 0, 0))
            g.alpha_composite(tint_alpha(b, glow, 0.9), (x, y))
            im.alpha_composite(g.filter(ImageFilter.GaussianBlur(18)))
            im.alpha_composite(tint_alpha(b, T(P['motif'])), (x, y))
    t = cfg['title']
    title = stretch_text(t['text'], t['size'], weight=t.get('weight', 200), sy=t.get('stretch', 1.18), vertical=t.get('vertical', True))
    tx, ty = t['x'], t['y']
    im = neon(im, title, (tx, ty), glow=glow, strength=t.get('strength', 1.6))
    boxes['title'] = (tx, ty, tx + title.width, ty + title.height)
    fr = cfg.get('frame', {'inset': 24, 'strength': 0.5})
    if fr:
        im = neon(im, screen_frame(W, H, fr.get('inset', 24)), (0, 0), glow=glow, strength=fr.get('strength', 0.5))
    im = chroma(im.convert('RGB'), cfg.get('chroma', 5)).convert('RGBA')
    ft = cfg.get('footer')
    if ft:
        footer_band(im, P['band'], ft.get('band', 190), ft.get('alpha', 225), ft.get('ramp', 90))
        draw_items(im, ft.get('items', []), P, boxes)
    return grain(vignette(im.convert('RGB'), cfg.get('vignette', 0.3)), cfg.get('grain', 8), seed=cfg.get('grain_seed', 2))


def draw_items(im, items, P, boxes):
    """小さな文字。kind=latin（Montserrat）か lyric（游明朝、かな小さめ・途切れた下線）。"""
    W, H = im.size
    d = ImageDraw.Draw(im)
    for k, it in enumerate(items):
        y = H - it['y_from_bottom'] if 'y_from_bottom' in it else it['y']
        col = T(P[it.get('color', 'text')])
        if it['kind'] == 'latin':
            f = font(it.get('font', 'mont_l'), it['size'])
            w = d.textlength(it['text'], font=f)
            x = {'left': it.get('x', 0), 'right': W - it.get('x', 0) - w, 'center': (W - w) / 2}[it.get('align', 'left')]
            d.text((x, y), it['text'], font=f, fill=col + (255,))
            boxes[it.get('name', 'item%d' % k)] = (x, y, x + w, y + it['size'] * 1.15)
        else:
            t = lyric_text(it['text'], it['size'], seed=it.get('seed', 0), underline=it.get('underline', True), color=col)
            x = {'left': it.get('x', 0), 'right': W - it.get('x', 0) - t.width, 'center': (W - t.width) // 2}[it.get('align', 'left')]
            im.alpha_composite(t, (int(x), int(y)))
            boxes[it.get('name', 'item%d' % k)] = (x, y, x + t.width, y + t.height)
            d = ImageDraw.Draw(im)


# ======================= corridor =======================
def letter_space(s):
    return ' '.join(list(s)).replace('   ', '     ')


def render_corridor(cfg, boxes):
    P = palette(cfg)
    W, H = cfg['size']
    r = rng(cfg.get('seed', 31))
    bg = cover(load(cfg, 'background').convert('RGB'), W, H)
    a = np.asarray(bg).astype(float) / 255
    lum = a.mean(2, keepdims=True)
    a = np.clip(lum ** 0.9 * np.array(P['tint']) * 1.55, 0, 1)
    co = cfg.get('core', {})
    yy, xx = np.mgrid[0:H, 0:W]
    core = np.exp(-(((xx - W * co.get('cx', 0.5)) / co.get('rx', 120)) ** 2 + ((yy - H * co.get('cy', 0.45)) / co.get('ry', 260)) ** 2))[..., None]
    a = 1 - (1 - a) * (1 - core * np.array(P['core']) * co.get('amount', 0.8))
    im = Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).convert('RGBA')
    for sl in cfg.get('slices', []):
        poly = [tuple(p) for p in sl['poly']]
        m = Image.new('L', (W, H), 0)
        ImageDraw.Draw(m).polygon(poly, fill=255)
        sh = ImageChops.offset(im, *sl['offset'])
        sh = Image.fromarray(np.clip(np.asarray(sh.convert('RGB')).astype(float) * sl['gain'], 0, 255).astype(np.uint8)).convert('RGBA')
        im = Image.composite(sh, im, m)
        e = Image.new('L', (W, H), 0)
        ImageDraw.Draw(e).line(poly[:2], fill=170, width=2)
        im = neon(im, e, (0, 0), glow=T(P['glow']), strength=cfg.get('slice_edge_strength', 0.25))
    pc = cfg.get('particles', {})
    if pc:
        bf = motif_line(cfg)
        sil = bf.point(lambda v: 255 if v < 200 else 0).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.MinFilter(5))
        pm = Image.new('L', (W, H), 0)
        kx, ky0, ky1 = pc.get('keep_out', [330, 400, 650])  # 題の周り（中心から左右 kx、上下 ky0〜ky1）は空ける
        for i in range(pc.get('count', 70)):
            s = int(abs(r.normal(0, 1)) * pc.get('spread', 26) + pc.get('min', 12))
            x, y = int(r.uniform(-20, W)), int(r.uniform(-20, H))
            if abs(x - W / 2) < kx and ky0 < y < ky1:
                continue
            b = sil.resize((s, int(s * 0.8)), Image.LANCZOS).rotate(r.uniform(-60, 60), expand=True)
            b = b.filter(ImageFilter.GaussianBlur(max(0.6, s / 40)))
            pm.paste(255, (x, y), b)
        im = neon(im, pm, (0, 0), glow=T(P['particle_glow']), strength=pc.get('strength', 0.7))
    t = cfg['title']
    sp = letter_space(t['text']) if t.get('letter_spaced', True) else t['text']
    f = font(t.get('font', 'mont_m'), t['size'])
    tw = int(ImageDraw.Draw(im).textlength(sp, font=f))
    tm = Image.new('L', (tw + 20, int(t['size'] * 1.6)), 0)
    ImageDraw.Draw(tm).text((10, 10), sp, font=f, fill=255)
    tm = tm.crop(tm.getbbox())
    tx, ty = (W - tm.width) // 2, t['y']
    im = neon(im, tm, (tx, ty), glow=T(P['title_glow']), strength=t.get('strength', 1.1))
    boxes['title'] = (tx, ty, tx + tm.width, ty + tm.height)
    if t.get('ornaments', True):
        dm = Image.new('L', (W, H), 0)
        dd = ImageDraw.Draw(dm)
        for cx in (tx - 40, tx + tm.width + 40):
            cy = ty + tm.height // 2
            dd.polygon([(cx - 14, cy), (cx, cy - 14), (cx + 14, cy), (cx, cy + 14)], outline=255, width=3)
            dd.ellipse((cx - 4, cy - 4, cx + 4, cy + 4), fill=255)
        im = neon(im, dm, (0, 0), glow=T(P['ornament_glow']), strength=0.7)
        boxes['title'] = (tx - 56, ty, tx + tm.width + 56, ty + tm.height)
    im = chroma(im.convert('RGB'), cfg.get('chroma', 6)).convert('RGBA')
    s = cfg.get('sub')
    if s:
        t2 = lyric_text(s['text'], s['size'], seed=s.get('seed', 6), underline=s.get('underline', False), color=T(P['sub']))
        x2 = (W - t2.width) // 2
        im.alpha_composite(t2, (x2, s['y']))
        boxes['sub'] = (x2, s['y'], x2 + t2.width, s['y'] + t2.height)
    ft = cfg.get('footer')
    if ft:
        footer_band(im, P['band'], ft.get('band', 170), ft.get('alpha', 200), ft.get('ramp', 80))
        d = ImageDraw.Draw(im)
        f3 = font(ft.get('font', 'mont_l'), ft['size'])
        w3 = d.textlength(ft['text'], font=f3)
        y3 = H - ft.get('y_from_bottom', 92)
        d.text(((W - w3) / 2, y3), ft['text'], font=f3, fill=T(P['date']) + (255,))
        boxes['date'] = ((W - w3) / 2, y3, (W + w3) / 2, y3 + ft['size'] * 1.15)
    return grain(vignette(im.convert('RGB'), cfg.get('vignette', 0.4)), cfg.get('grain', 9), seed=cfg.get('grain_seed', 3))


def render(path, out=None):
    cfg = json.load(open(path, encoding='utf-8'))
    cfg['_dir'] = os.path.dirname(os.path.abspath(path))
    boxes = {}
    img = {'neon': render_neon, 'corridor': render_corridor}[cfg['layout']](cfg, boxes)
    out = out or os.path.join(cfg['_dir'], cfg.get('output', 'out.png'))
    img.save(out)
    bad = text_boxes_ok(boxes, *img.size)
    print(out, 'text check:', bad or 'OK')
    return out, bad


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(1)
    _, bad = render(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    sys.exit(1 if bad else 0)
