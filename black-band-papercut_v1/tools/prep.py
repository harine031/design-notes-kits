"""黒帯と白地の切り絵：素材の下ごしらえ。python tools/prep.py（examples/art の絵から examples/g を作る）
素材の絵は ComfyUI の生成物（examples/art の a1・a2・b1・d2）。
- A：歩く二人（a1・a2）の白地を抜く（a1 は脚の間に閉じた白も抜く）。群れ用に a1・a2・b1・d2 の黒い影絵を作る。
- C：後ろ姿 b1 を灰色へ寄せた版（額の前に立つ）と、額の中の群れ用の影絵。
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


def cutout(a, tol=.035, seeds=()):
    ref = np.median(a[:6].reshape(-1, 3), 0)
    near = np.abs(a - ref).max(2) < tol
    m = nd.binary_erosion(near, iterations=1, border_value=1)
    bg = edge_bg(m)
    lab, _ = nd.label(m)
    for x0, y0, x1, y1 in seeds:             # 脚の間などの閉じた地：枠の中に収まる大きな白の塊
        for i in np.unique(lab[y0:y1, x0:x1]):
            if i == 0:
                continue
            ys, xs = np.where(lab == i)
            if len(ys) > 3000 and xs.min() >= x0 and xs.max() <= x1 and ys.min() >= y0 and ys.max() <= y1:
                bg |= lab == i
    bg = nd.binary_dilation(bg, iterations=2, mask=np.abs(a - ref).max(2) < tol * 1.7)
    fg = ~bg
    lab, n = nd.label(fg)
    sizes = nd.sum(np.ones(fg.shape), lab, range(1, n + 1))
    fg = lab == (int(sizes.argmax()) + 1)
    fg = nd.binary_fill_holes(fg) & ~bg
    return nd.gaussian_filter(fg.astype(np.float32), .6)


INK = hx('#161612')
for name, tol, seeds in [('a1', .03, [(260, 840, 450, 1260)]), ('a2', .035, []), ('b1', .03, []), ('d2', .035, [])]:
    a = load(ART / f'{name}.png')
    al = cutout(a, tol, seeds)
    sl = trimbox(al)
    save_rgba(a[sl], al[sl], G / f'{name}.png')
    save_rgba(np.broadcast_to(INK, a[sl].shape), al[sl], G / f'{name}_k.png')
    if name == 'b1':
        L = luma(a[sl])[..., None]
        grey = np.clip((L - .5) * 1.18 + .5, 0, 1) * .94
        mix = grey * .86 + a[sl] * .14            # 色をほぼ落とす（帽子と髪の金だけうっすら残る）
        save_rgba(mix, al[sl], G / 'b1_grey.png')
print('ok')
