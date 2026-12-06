"""赤と黒の夜更け線画：素材の下ごしらえ。python tools/prep.py（examples/art の絵から examples/g を作る）
素材の絵は ComfyUI の生成物（examples/art の r1・s2・t3・f2）。
- A：寝そべる人物の白地を抜く。
- B：仮面の立ち姿を切り抜き、同じ絵から白い影絵・金の線の顔・赤い線だけの寄りを作る。
- D・F：黒地用の白線画。線は「ぼかしの差（DoG）」で拾い、細い黒だけ足す（太い黒の面は線にしない＝輪郭だけ残る）。
"""
import sys
from pathlib import Path
import numpy as np
from scipy import ndimage as nd
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from imgtools import load, save_rgba, luma, hx

ART = HERE.parent / 'examples' / 'art'
G = HERE.parent / 'examples' / 'g'
G.mkdir(exist_ok=True)


def edge_bg(mask):
    lab, _ = nd.label(mask)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    return np.isin(lab, list(edge))


def trimbox(al, pad=4):
    ys, xs = np.where(al > .05)
    return slice(max(ys.min() - pad, 0), ys.max() + pad), slice(max(xs.min() - pad, 0), xs.max() + pad)


def cutout(a, thr=.94):
    bg = edge_bg(nd.binary_erosion(a.min(2) > thr, iterations=1, border_value=1))
    bg = nd.binary_dilation(bg, iterations=2, mask=a.min(2) > thr - .06)
    fg = ~bg
    lab, n = nd.label(fg)
    sizes = nd.sum(np.ones(fg.shape), lab, range(1, n + 1))
    fg = np.isin(lab, np.where(sizes > sizes.max() * .01)[0] + 1)
    return nd.gaussian_filter(fg.astype(np.float32), .6)


def lineart(L, s1=.8, s2=2.6, t=.025, k=.07, dark=.3, thick=4):
    g1, g2 = nd.gaussian_filter(L, s1), nd.gaussian_filter(L, s2)
    dog = np.clip((g2 - g1 - t) / k, 0, 1)
    d = L < dark
    thin = d & ~nd.binary_opening(d, iterations=thick)
    return np.maximum(dog, thin.astype(np.float32))


# A
a = load(ART / 'r1.png')
al = cutout(a)
sl = trimbox(al)
save_rgba(a[sl], al[sl], G / 'a_girl.png')

# B
s = load(ART / 's2.png')
al = cutout(s)
sl = trimbox(al)
save_rgba(s[sl], al[sl], G / 'b_girl.png')
save_rgba(np.broadcast_to(hx('#FEFDFD'), s[sl].shape), al[sl], G / 'b_white.png')
head = (slice(20, 360), slice(180, 540))                              # 顔の寄り（元の座標）
Lh = luma(s[head])
save_rgba(np.broadcast_to(hx('#BBA671'), Lh.shape + (3,)), lineart(Lh, .7, 2.2, .02, .06, .35, 3), G / 'b_gold.png')
Ls = luma(s)
save_rgba(np.broadcast_to(hx('#D4222B'), Ls.shape + (3,)), lineart(Ls, .9, 3, .02, .06, .3, 4) * (al > .5), G / 'b_red.png')

# D：受話器の横顔
t = load(ART / 't3.png')
Lt = luma(t)
m = lineart(Lt, .8, 2.6, .025, .07, .28, 4)
save_rgba(np.broadcast_to(hx('#FEFDFD'), Lt.shape + (3,)), m, G / 'd_line.png')

# F：懐中時計（左の瓶の輪郭は地の色で消す）
f = load(ART / 'f2.png')
f[130:626, 120:331] = f[60, 60]
Lf = luma(f)
m = lineart(Lf, .8, 2.6, .025, .07, .3, 4)
save_rgba(np.broadcast_to(hx('#FEFDFD'), Lf.shape + (3,)), m, G / 'f_line.png')
print('ok')
