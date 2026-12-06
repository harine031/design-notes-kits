"""色の仕上げ：python tools/grade.py（先に tools/key.py）
- 背景：盤面の大きさへ切り抜き、回の色の4段階（boards.json の tone）へ寄せる。題の入る上の帯は暗く静かに、奥は少しぼかす。
- 盗品：同じ4段階へ染める（色調をそろえる）。強い光の点だけは光の色のまま残し、右上から細い縁光、下側は環境の色で沈める。
入力：examples/art/thief_{k}_bg.jpg・examples/cut/{k}.png、examples/boards.json
出力：examples/g/{k}_bg.jpg（盤面の大きさ）、examples/g/{k}_obj.png（切り抜きの大きさ）
"""
import json
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parents[1] / 'examples'
ART = HERE / 'art'
G = HERE / 'g'
G.mkdir(exist_ok=True)
B = json.loads((HERE / 'boards.json').read_text(encoding='utf-8'))


def hx(c):
    return np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255


def ramp(lum, stops, at=(0, .34, .68, 1)):
    cols = [hx(c) for c in stops]
    return np.dstack([np.interp(lum, at, [c[i] for c in cols]) for i in range(3)])


def luma(x):
    return x @ np.array([.299, .587, .114], np.float32)


def smooth(x0, x1, x):
    t = np.clip((x - x0) / (x1 - x0), 0, 1)
    return t * t * (3 - 2 * t)


for k, o in B.items():
    W, H = o['size']
    tone = o['tone']
    # ---------- 背景
    im = Image.open(ART / f'thief_{k}_bg.jpg').convert('RGB')
    r = max(W / im.width, H / im.height) * o.get('bg_zoom', 1.0)
    im = im.resize((round(im.width * r), round(im.height * r)), Image.LANCZOS)
    fx, fy = o.get('bg_focus', (.5, .5))
    x = round((im.width - W) * fx); y = round((im.height - H) * fy)
    im = im.crop((x, y, x + W, y + H))
    near = np.asarray(im.filter(ImageFilter.GaussianBlur(1.1))).astype(np.float32) / 255
    far = np.asarray(im.filter(ImageFilter.GaussianBlur(5))).astype(np.float32) / 255
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    ny, nx = yy / H, xx / W
    depth = 1 - smooth(.18, .62, ny)[..., None]          # 上（奥）ほどぼかす
    bg = near * (1 - depth) + far * depth
    lum = luma(bg)
    lo, hi = np.percentile(lum, 2), np.percentile(lum, 99.5)
    lum = np.clip((lum - lo) / (hi - lo), 0, 1) ** o.get('bg_gamma', 1.0)
    bg = bg + (ramp(lum, tone) - bg) * o.get('bg_mix', .86)
    # 題の帯を静かに（暗い回は沈め、明るい回は淡くする）
    band = (1 - smooth(o['quiet'][0], o['quiet'][1], ny))[..., None]
    calm = hx(tone[0]) if not o.get('light') else hx(tone[3])
    bg = bg + (calm - bg) * band * o.get('quiet_amt', .62)
    # 周辺を落とす
    d = np.sqrt(((nx - .5) * 1.0) ** 2 + ((ny - .56) * H / W * .9) ** 2)
    vig = smooth(.32, .9, d)[..., None]
    edge = hx(tone[0]) if not o.get('light') else hx(o.get('edge', tone[1]))
    bg = bg + (edge - bg) * vig * o.get('vig', .55)
    Image.fromarray((np.clip(bg, 0, 1) * 255 + .5).astype(np.uint8)).save(G / f'{k}_bg.jpg', quality=94)

    # ---------- 盗品
    cut = np.asarray(Image.open(HERE / 'cut' / f'{k}.png')).astype(np.float32) / 255
    rgb, a = cut[..., :3], cut[..., 3]
    h, w = a.shape
    lum = luma(rgb)
    sel = a > .5
    lo, hi = np.percentile(lum[sel], 1), np.percentile(lum[sel], 99.7)
    lum = np.clip((lum - lo) / (hi - lo), 0, 1) ** o.get('obj_gamma', 1.0)
    t = ramp(lum, tone)
    obj = rgb + (t - rgb) * o.get('obj_mix', .84)
    # 強い光の点は光の色で残す
    spec = smooth(.90, 1.0, lum)[..., None]
    obj = obj + (hx(tone[3]) - obj) * spec * .7
    # 下側を環境の色で沈める
    oy = np.mgrid[0:h, 0:w][0].astype(np.float32) / h
    sink = smooth(.45, 1.0, oy)[..., None] * o.get('sink', .35)
    obj = obj * (1 - sink) + obj * hx(tone[1]) * sink
    # 右上からの細い縁光（輪郭の内側）
    solid = (a > .5).astype(np.float32)
    px = max(2, round(w / 420))
    dx, dy = -px * 2, px * 2
    shifted = nd.shift(solid, (dy, dx), order=0)
    rim = np.clip(solid - shifted, 0, 1)
    rim = nd.gaussian_filter(rim, px * .6)
    rim = np.clip(rim * 1.6, 0, 1) * solid
    rc = hx(o.get('rim', tone[3]))
    obj = 1 - (1 - obj) * (1 - rc * rim[..., None] * o.get('rim_amt', .55))
    out = np.dstack([np.clip(obj, 0, 1), a])
    Image.fromarray((out * 255 + .5).astype(np.uint8), 'RGBA').save(G / f'{k}_obj.png')
    print(k, (W, H), 'obj', (w, h))
