"""素材の後処理：彩度を抑えて藤色へ寄せ、木漏れ日の白を落とす。水彩の不定形で白地に切り抜く。"""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage
HERE = Path(__file__).resolve().parents[1] / 'examples' / 'art'
rng = np.random.default_rng(12)

def noise(h, w, cell, seed):
    r = np.random.default_rng(seed)
    a = r.random((h // cell + 3, w // cell + 3)).astype(np.float32)
    return ndimage.zoom(a, cell, order=3)[:h, :w]

def fbm(h, w, seed, cells=(220, 90, 36, 12), amps=(1, .55, .3, .16)):
    s = sum(noise(h, w, c, seed + i) * k for i, (c, k) in enumerate(zip(cells, amps)))
    return s / sum(amps)

def soft(name, W, H, dx=0, dy=0, scale=None, dapple=70, seed=1, mix=1.0, lift=.0):
    im = Image.open(HERE / f'{name}.png').convert('RGB')
    s = scale or max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s + .5), int(im.height * s + .5)), Image.LANCZOS)
    x0 = int(np.clip((im.width - W) / 2 + dx, 0, im.width - W)); y0 = int(np.clip((im.height - H) / 2 + dy, 0, im.height - H))
    a = np.asarray(im.crop((x0, y0, x0 + W, y0 + H)), np.float32) / 255
    l = (a @ np.array([.299, .587, .114], np.float32))[..., None]
    a = l + (a - l) * .46
    lo = np.array([.285, .245, .40], np.float32)
    a = lo + a * (1 - lo) * np.array([1.0, .985, .99], np.float32)
    a = 1 - (1 - a) * (1 - lift)
    # 藤色の霞
    haze = np.array([.80, .76, .90], np.float32)
    a = a * .84 + haze * .16
    # 木漏れ日
    r = np.random.default_rng(seed); spots = np.zeros((H, W), np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    for _ in range(dapple):
        cx, cy = r.uniform(0, W), r.uniform(H * .25, H); rx = r.uniform(5, 26)
        m = ((xx - cx) / rx) ** 2 + ((yy - cy) / (rx * r.uniform(.5, .9))) ** 2
        spots = np.maximum(spots, np.clip(1.25 - m, 0, 1) * r.uniform(.25, .7))
    spots = ndimage.gaussian_filter(spots, 2.5)[..., None]
    a = a + (1 - a) * spots
    return (a * mix * 255).clip(0, 255)

def save(arr, name):
    Image.fromarray(np.asarray(arr).astype(np.uint8)).save(HERE / name)

def window(arr, name, blobs, seed, soft_edge=.035):
    H, W = arr.shape[:2]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    n = fbm(H, W, seed) - .5; n2 = fbm(H, W, seed + 40, (60, 22, 8), (1, .6, .35)) - .5
    d = np.full((H, W), -9, np.float32)
    for cx, cy, rx, ry in blobs:
        d = np.maximum(d, 1 - np.hypot((xx - cx * W) / (rx * W), (yy - cy * H) / (ry * H)))
    v = d + n * .9 + n2 * .42
    m = np.clip(v / soft_edge, 0, 1)
    pale = np.clip((v + .13) / .05, 0, 1) * .38       # 外側の薄いにじみ
    edge = np.clip(1 - np.abs(v - .03) / .03, 0, 1) * .16  # 縁の絵の具だまり
    a = np.maximum(m, pale)[..., None]
    col = arr - edge[..., None] * np.array([40, 46, 24], np.float32)
    save(255 - (255 - col) * a, name)

def wash(W, H, name, seed):
    base = np.zeros((H, W, 3), np.float32) + np.array([254, 246, 251], np.float32)
    for i, (c, k) in enumerate([((250, 222, 240), .9), ((236, 224, 246), .55), ((255, 255, 255), .9)]):
        m = np.clip((fbm(H, W, seed + i * 11, (300, 110, 44, 14)) - .47) * 7, 0, 1)
        m = ndimage.gaussian_filter(m, 3)[..., None] * k
        base = base * (1 - m) + np.array(c, np.float32) * m
    r = np.random.default_rng(seed); yy, xx = np.mgrid[0:H, 0:W]
    for _ in range(46):
        cx, cy, R = r.uniform(0, W), r.uniform(0, H), r.uniform(6, 34)
        m = np.clip(1.15 - (((xx - cx) ** 2 + (yy - cy) ** 2) / R ** 2), 0, 1)[..., None] * .5
        base = base * (1 - m) + np.array([255, 253, 255], np.float32) * m
    ex = np.clip((np.abs(xx - W / 2) / (W / 2) - .62) / .38, 0, 1)[..., None]
    base = base + (255 - base) * ex * .75
    save(base.clip(0, 255), name)

if __name__ == '__main__':
    save(soft('a1', 2304, 1317, scale=2304 / 1344, dapple=120, seed=3)[100:1180, :, :], 'a1_f.png')
    b = soft('b1', 1080, 1350, scale=1.26, dy=130, dapple=80, seed=5, lift=.05)
    window(b, 'b1_w.png', [(.55, .40, .50, .30), (.30, .56, .34, .17), (.80, .22, .28, .17), (.70, .66, .36, .15)], 51)
    save(soft('d1', 1080, 1920, scale=1.45, dapple=90, seed=7), 'd1_f.png')
    wash(1080, 1080, 'c_wash.png', 33)
    e = np.zeros((1080, 1920, 3), np.float32) + 255
    wash(1920, 1080, 'e_wash.png', 81)
    t = np.asarray(Image.open(HERE / 'e_wash.png'), np.float32)
    t = 255 - (255 - soft('x1', 1920, 1080, dapple=40, seed=9, lift=.18))
    window(t, 'e_win.png', [(.0, .02, .22, .30), (1.07, 1.0, .23, .34), (.98, .05, .09, .13)], 77, soft_edge=.06)
