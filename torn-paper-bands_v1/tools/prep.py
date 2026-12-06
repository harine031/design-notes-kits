"""破れ紙の帯と札：素材の下ごしらえ。python tools/prep.py（examples/art の絵から examples/g を作る）
素材の絵は ComfyUI の生成物（examples/art の g1・k5・f1・f2・f3）。
- A：放送部員の白地を抜く。
- C：立ち姿を深緑一色の影絵に（窓の中で逆光に見せる）。
- F：ラジカセの白地を抜く。生成された読めない字は、表示窓とカセットの札は無地の札に描き直し、小さな刻印は周りの色でならす。
- G：望遠鏡の丘の夜景を、夜の紺へ寄せて尖り窓用に切る。
- H：香水瓶の白地を抜く（下の映り込みは切る）。
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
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


def cutout(a, tol=.05, keep=.01, bottom=True):
    ref = np.median(a[:6].reshape(-1, 3), 0)
    near = np.abs(a - ref).max(2) < tol
    m = nd.binary_erosion(near, iterations=1, border_value=1)
    if not bottom:   # 下端で切れる胸像は、下の縁から地を探さない（白いシャツを抜かない）
        m = np.vstack([m, np.zeros((1, m.shape[1]), bool)])
    bg = edge_bg(m)[:a.shape[0]]
    bg = nd.binary_dilation(bg, iterations=2, mask=np.abs(a - ref).max(2) < tol * 1.6)
    fg = ~bg
    lab, n = nd.label(fg)
    sizes = nd.sum(np.ones(fg.shape), lab, range(1, n + 1))
    fg = np.isin(lab, np.where(sizes > sizes.max() * keep)[0] + 1)
    return nd.gaussian_filter(fg.astype(np.float32), .6)


def trimbox(al, pad=4):
    ys, xs = np.where(al > .05)
    return slice(max(ys.min() - pad, 0), ys.max() + pad), slice(max(xs.min() - pad, 0), xs.max() + pad)


# A
a = load(ART / 'g1.png')
al = cutout(a, .04, bottom=False)
sl = trimbox(al)
save_rgba(a[sl], al[sl], G / 'a_girl.png')

# C：影絵
k = load(ART / 'k5.png')
al = cutout(k, .06)
sl = trimbox(al)
save_rgba(np.broadcast_to(hx('#173D30'), k[sl].shape), al[sl], G / 'c_sil.png')

# F：ラジカセ
im = Image.open(ART / 'f1.png').convert('RGB')
d = ImageDraw.Draw(im)
for box in ((444, 246, 706, 300), (498, 386, 646, 430), (416, 566, 692, 648)):
    x0, y0, x1, y1 = box
    d.rounded_rectangle(box, radius=10, fill=(222, 234, 232), outline=(24, 40, 44), width=6)
    for kk in (1, 2, 3):
        y = y0 + (y1 - y0) * kk // 4
        d.line([(x0 + 24, y), (x1 - 24, y)], fill=(40, 120, 124), width=3)
f = np.asarray(im).astype(np.float32) / 255
med = np.asarray(im.filter(ImageFilter.MedianFilter(21))).astype(np.float32) / 255
for x0, y0, x1, y1 in ((250, 380, 380, 440), (715, 380, 845, 440), (730, 545, 800, 575)):
    f[y0:y1, x0:x1] = med[y0:y1, x0:x1]                  # 小さな刻印は周りの色でならす
f[616:650, 252:358] = f[600, 305]                   # 左下のつまみの読めない字は黒で塗る
al = cutout(f, .045)
sl = trimbox(al)
save_rgba(f[sl], al[sl], G / 'f_radio.png')

# G：夜景（紺へ寄せる）
n = crop(load(ART / 'f3.png'), (0, .02, 1, 1), (760, 1300))
L = luma(n)
navy = hx('#14163A') + (hx('#DCE6FF') - hx('#14163A')) * np.clip(L * 1.15, 0, 1)[..., None] ** 1.1
save(n * .55 + navy * .45, G / 'g_night.jpg')

# H：香水瓶
p = load(ART / 'f2.png')[:902]
al = cutout(p, .035)
sl = trimbox(al)
save_rgba(p[sl], al[sl], G / 'h_bottle.png')
print('ok')
