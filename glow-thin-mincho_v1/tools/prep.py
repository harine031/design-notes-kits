"""にじむ光と細明朝：素材の下ごしらえ。python tools/prep.py（examples/art の絵から examples/g を作る）
素材の絵は ComfyUI の生成物（examples/art の a6・c3・s1・d4・f3）。
- A：後ろ姿 a6 を切り抜き、上半身を2倍に。夕日の逆光で沈めた版と、髪と肩の縁に乗る光の版を分ける。
- C：横顔 c3 を淡い水彩の人物に（紙の白へ寄せ、輪郭はにじませる）。海沿いの町 s1 を淡い桃色の写真に。
- D：横顔 d4 を切り抜き、青緑の縁の光の版を作る。
- F：浜辺のベンチ f3 を縦の盤面へ切り、夕日の橙を少し強める。
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from imgtools import load, save, save_rgba, crop, luma, hx

ART = HERE.parent / 'examples' / 'art'
G = HERE.parent / 'examples' / 'g'
G.mkdir(exist_ok=True)


def edge_bg(mask):
    lab, _ = nd.label(mask)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    return np.isin(lab, list(edge))


def cutout(a, tol=.035, bottom=True, keep=.01):
    ref = np.median(a[:6].reshape(-1, 3), 0)
    near = np.abs(a - ref).max(2) < tol
    m = nd.binary_erosion(near, iterations=1, border_value=1)
    if not bottom:
        m = np.vstack([m, np.zeros((1, m.shape[1]), bool)])
    bg = edge_bg(m)[:a.shape[0]]
    bg = nd.binary_dilation(bg, iterations=2, mask=np.abs(a - ref).max(2) < tol * 1.7)
    fg = ~bg
    lab, n = nd.label(fg)
    sizes = nd.sum(np.ones(fg.shape), lab, range(1, n + 1))
    fg = np.isin(lab, np.where(sizes > sizes.max() * keep)[0] + 1)
    return nd.gaussian_filter(fg.astype(np.float32), .6)


def trimbox(al, pad=4):
    ys, xs = np.where(al > .05)
    return slice(max(ys.min() - pad, 0), ys.max() + pad), slice(max(xs.min() - pad, 0), xs.max() + pad)


def up2(x):
    return nd.zoom(x, (2, 2, 1) if x.ndim == 3 else (2, 2), order=3).clip(0, 1)


def rim(al, dx, dy, w=5, blur=2.2):
    """光源の側（dx, dy の逆）の縁だけを拾う。"""
    sh = nd.shift(al, (dy * w, dx * w), order=1, cval=0)
    r = np.clip(al - sh, 0, 1)
    return np.clip(nd.gaussian_filter(r, blur) * 1.6, 0, 1) * al


# A：後ろ姿の上半身を2倍に、逆光で沈める
a = load(ART / 'a6.png')
al = cutout(a, .035)
sl = trimbox(al)
a, al = a[sl], al[sl]
h = int(a.shape[0] * .62)                     # 頭から腰まで
a, al = up2(a[:h]), up2(al[:h])
a = nd.gaussian_filter(a, (.7, .7, 0))
L = luma(a)[..., None]
dark = hx('#2A140C') + (hx('#8A4A22') - hx('#2A140C')) * np.clip(L * 1.1, 0, 1) ** 1.4
save_rgba(a * .18 + dark * .82, al, G / 'a_back.png')
r = rim(al, 1, 1, 6, 2.6)                    # 夕日は左上の奥
save_rgba(np.broadcast_to(hx('#FFD9A2'), a.shape), r, G / 'a_rim.png')

# C：淡い水彩の横顔
c = load(ART / 'c3.png')
al = cutout(c, .03, bottom=False)
sl = trimbox(al)
c, al = c[sl], al[sl]
soft = nd.gaussian_filter(c, (1.1, 1.1, 0))
L = luma(soft)[..., None]
wash = soft * .62 + .38                                   # 紙の白へ寄せる
wash = wash * (1 - .18 * (1 - L)) * hx('#FFF4EA')
rng = np.random.default_rng(27)
grain = nd.gaussian_filter(rng.random(c.shape[:2]), 1.4)[..., None]
wash = np.clip(wash + (grain - .5) * .06, 0, 1)
fade = nd.gaussian_filter(nd.binary_erosion(al > .5, iterations=6).astype(np.float32), 7)   # 輪郭はにじませる
yy = np.linspace(0, 1, al.shape[0])[:, None]
fade = fade * np.clip((1 - yy) / .22, 0, 1) ** .8         # 下はとけて消える
save_rgba(wash, np.clip(fade, 0, 1), G / 'c_girl.png')
s = crop(load(ART / 's1.png'), (0, 0, 1, 1), (900, 616))
s = nd.gaussian_filter(s, (2.4, 2.4, 0))
s = s * .5 + .5
s = s * hx('#FFE4DC') * 1.02
save(np.clip(s, 0, 1), G / 'c_town.jpg')

# D：横顔（青緑の縁の光）
d = load(ART / 'd4.png')
al = cutout(d, .035, bottom=False)
sl = trimbox(al)
d, al = d[sl], al[sl]
save_rgba(d, al, G / 'd_girl.png')
save_rgba(np.broadcast_to(hx('#9CF2E6'), d.shape), rim(al, -1, .3, 5, 1.8), G / 'd_rim.png')

# F：浜辺のベンチ
f = crop(load(ART / 'f3.png'), (0, 0, 1, 1), (1080, 1350))
L = luma(f)[..., None]
warm = np.clip(f * np.array([1.06, .98, .9]) + (L - .5) * .08, 0, 1)
save(warm, G / 'f_beach.jpg')
print('ok')
