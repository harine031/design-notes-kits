"""盗品の切り抜き：単色の地（緑・マゼンタ）で生成した絵から、色差で地を抜く。
python tools/key.py  → examples/cut/{k}.png（examples/art/thief_{k}_obj.jpg から）
- 地の色は四隅から測る。alpha は「地の色らしさ」の差から出し、半端な所は地色を差し引いて元の色を戻す（ガラスが半透明になる）。
- 色かぶりは、地の色の成分が他の成分を超えた分だけ削る。
- 新しい盗品は KEY に「キー: 'green' か 'magenta'」を足す。
"""
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd

HERE = Path(__file__).resolve().parents[1] / 'examples'
ART = HERE / 'art'
OUT = HERE / 'cut'
OUT.mkdir(exist_ok=True)
KEY = {'a': 'magenta', 'b': 'green', 'c': 'green', 'd': 'green', 'e': 'green'}


def keyness(c, kind):
    r, g, b = c[..., 0], c[..., 1], c[..., 2]
    return g - np.maximum(r, b) if kind == 'green' else np.minimum(r, b) - g


for k, kind in KEY.items():
    im = np.asarray(Image.open(ART / f'thief_{k}_obj.jpg').convert('RGB')).astype(np.float32) / 255
    h, w, _ = im.shape
    s = 24
    corners = np.concatenate([im[:s, :s].reshape(-1, 3), im[:s, -s:].reshape(-1, 3), im[-s:, :s].reshape(-1, 3), im[-s:, -s:].reshape(-1, 3)])
    K = np.median(corners, 0)
    dk = float(keyness(K[None, None], kind)[0, 0])
    d = keyness(im, kind)
    # 地に近いほど 0。少しの余裕（lo）を持たせ、線の際は硬めに
    lo, hi = .10 * dk, .80 * dk
    a = 1 - np.clip((d - lo) / (hi - lo), 0, 1)
    # 地と同じ色の小さな穴は残し、外とつながる地だけ確実に抜く
    bgmask = a < .02
    lab, n = nd.label(bgmask)
    edge_labels = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    outside = np.isin(lab, list(edge_labels))
    a[outside] = 0
    # 地の色を差し引いて元の色へ戻す
    aa = np.maximum(a, 1e-3)[..., None]
    fg = (im - (1 - aa) * K) / aa
    fg = np.where(a[..., None] > .995, im, fg)
    fg = np.clip(fg, 0, 1)
    # 色かぶり取り
    if kind == 'green':
        fg[..., 1] = np.minimum(fg[..., 1], np.maximum(fg[..., 0], fg[..., 2]) * 1.02)
    else:
        m = np.maximum(fg[..., 1], .5 * (fg[..., 0] + fg[..., 2]) - .05)
        excess = np.clip(np.minimum(fg[..., 0], fg[..., 2]) - fg[..., 1], 0, None) * (1 - a) ** .5
        fg[..., 0] -= excess * .9; fg[..., 2] -= excess * .9
    # いちばん大きな塊と、それに近い塊だけ残す（ちりを消す）
    solid = a > .5
    lab, n = nd.label(solid)
    if n > 1:
        sizes = nd.sum(solid, lab, range(1, n + 1))
        keep = [i + 1 for i, s_ in enumerate(sizes) if s_ > sizes.max() * .002]
        near = nd.binary_dilation(np.isin(lab, keep), iterations=12)
        a = np.where(near, a, 0)
    a = nd.gaussian_filter(a, .6) * (a > 0)
    # 余白を切る
    ys, xs = np.where(a > .02)
    y0, y1, x0, x1 = max(ys.min() - 8, 0), min(ys.max() + 9, h), max(xs.min() - 8, 0), min(xs.max() + 9, w)
    rgba = np.dstack([fg, a])[y0:y1, x0:x1]
    Image.fromarray((rgba * 255 + .5).astype(np.uint8), 'RGBA').save(OUT / f'{k}.png')
    print(k, kind, np.round(K * 255).astype(int), (x1 - x0, y1 - y0), 'semi', round(float(((a > .05) & (a < .95)).mean()), 4))
