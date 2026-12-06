"""桃色ハートの市松：素材の下ごしらえ。python tools/prep.py（examples/art の絵から examples/g を作る）
素材の絵は ComfyUI の生成物（examples/art の a4・b1・c1・d1）。
- A：机を切り落とし、白地を抜く。髪と腕の間に閉じた白も抜く（顔の白は残す）。右下へずらす灰桃の影の版も作る。
- B：灰色がかった地（彩度の低い明るい面）を縁から抜く。
- C：顔の寄りを丸窓用に正方形で切る。
- D：白地を抜き、足元の青灰の影の板を消す。
"""
import sys
from pathlib import Path
import numpy as np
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


def trim(rgb, al, pad=4):
    ys, xs = np.where(al > .08)
    y0, y1, x0, x1 = max(ys.min() - pad, 0), ys.max() + pad, max(xs.min() - pad, 0), xs.max() + pad
    return rgb[y0:y1, x0:x1], al[y0:y1, x0:x1]


def soft(bg, it=1, f=.7):
    return np.clip(1 - nd.gaussian_filter(nd.binary_dilation(bg, iterations=it).astype(np.float32), f), 0, 1)


# A：頬づえの人物（机は下の 10% 強）
a = load(ART / 'a4.png')
a = a[:int(a.shape[0] * .897)]
white = a.min(2) > .955
bg = edge_bg(white)
# 閉じた白：広く、顔より下で、左右の端寄りの塊だけ抜く
lab, n = nd.label(white & ~bg)
h, w = white.shape
for i, sl in enumerate(nd.find_objects(lab), 1):
    m = lab[sl] == i
    cx = (sl[1].start + sl[1].stop) / 2
    if m.sum() > 500 and sl[0].start > h * .08 and (cx < w * .36 or cx > w * .66):
        bg[sl] |= m
al = soft(bg)
al[195:268, 465:566] = 0     # 左に浮いた小さなハート（元の絵の座標で測った範囲）
# 小さなハート（左に浮いた飾り）は消す
lab, n = nd.label(al > .5)
sizes = nd.sum(np.ones_like(al), lab, range(1, n + 1))
al[(lab > 0) & ~np.isin(lab, np.where(sizes > sizes.max() * .05)[0] + 1)] = 0
rgb, al = trim(a, al)
save_rgba(rgb, al, G / 'a_girl.png')
save_rgba(np.broadcast_to(hx('#C99AAF'), rgb.shape), al, G / 'a_shadow.png')

# B：寝そべる人物（灰色の地）
b = load(ART / 'b1.png')
near = (b.min(2) > .74) & (b.max(2) - b.min(2) < .075)
bg = edge_bg(nd.binary_erosion(near, iterations=2, border_value=1))
bg = nd.binary_dilation(bg, iterations=3, mask=near)
rgb, al = trim(b, soft(bg))
save_rgba(rgb, al, G / 'b_girl.png')

# C：顔の寄り
save(crop(load(ART / 'c1.png'), (.02, 0, .98, .96), (900, 900)), G / 'c_face.jpg')

# D：寝そべる人物（青灰の床の影を消す）
d = load(ART / 'd1.png')
bg = edge_bg(d.min(2) > .94)
floor = (d[..., 2] - d[..., 0] > .07) & (d[..., 2] < .9) & (d[..., 2] > .45)
floor[:int(d.shape[0] * .5)] = False
floor = nd.binary_dilation(nd.binary_opening(floor, iterations=1), iterations=1)
bg = edge_bg(bg | floor) | floor
al = soft(bg)
lab, n = nd.label(al > .5)
sizes = nd.sum(np.ones_like(al), lab, range(1, n + 1))
al[(lab > 0) & (lab != np.argmax(sizes) + 1)] = 0          # 浮いた小さなハートは落とす
al[:int(d.shape[0] * .2), int(d.shape[1] * .9):] = 0        # 右上の小さなハートの線
rgb, al = trim(d, al)
save_rgba(rgb, al, G / 'd_girl.png')
print('ok')
