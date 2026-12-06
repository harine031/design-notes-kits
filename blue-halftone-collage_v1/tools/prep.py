"""青の網点図形コラージュ：素材の下ごしらえ。python tools/prep.py（examples/art の絵から examples/g を作る）
素材の絵は ComfyUI の生成物（examples/art の a2・c1・f1・f2）。
- A：白地を抜き、淡い版へ（明部は白へ飛ばし、影は水色〜青の階調。シンバルの金色は水色へ置き換える）。
- C：跳ぶ人物を群青一色の影に。影をずらす四角の網点の版も作る。
- F：写真機を群青→白の2色版に（生成された偽の銘は消す）。
- G：ヘッドホンを淡い版に（左へ伸びる長い影は落とす）。
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage as nd
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from imgtools import load, save_rgba, luma, levels, hx, cutout_white

ART = HERE.parent / 'examples' / 'art'
G = HERE.parent / 'examples' / 'g'
G.mkdir(exist_ok=True)


def ramp(L, stops):
    at = [s[0] for s in stops]
    cols = [hx(s[1]) for s in stops]
    return np.dstack([np.interp(L, at, [c[i] for c in cols]) for i in range(3)])


def trim(rgb, al, pad=4):
    ys, xs = np.where(al > .08)
    y0, y1, x0, x1 = max(ys.min() - pad, 0), ys.max() + pad, max(xs.min() - pad, 0), xs.max() + pad
    return rgb[y0:y1, x0:x1], al[y0:y1, x0:x1]


PALE = [(0, '#0B2A7A'), (.18, '#0A4FD0'), (.42, '#0A74F5'), (.66, '#7FDDFB'), (.86, '#E6FAFF'), (1, '#FFFFFF')]


def pale(a, keep=.42, gold_box=None):
    """淡い版：明るさは水色の階調に、元の色味（肌の赤み）は少しだけ残す。"""
    L = luma(a)
    t = ramp(np.clip(L * 1.06, 0, 1) ** .8, PALE)
    chroma = a - L[..., None]
    k = np.full(L.shape, keep, np.float32)
    if gold_box:
        h, w = L.shape
        x0, y0, x1, y1 = gold_box
        gold = (a[..., 0] - a[..., 2] > .12) & (a[..., 1] - a[..., 2] > .06)
        box = np.zeros_like(gold); box[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = True
        k[gold & box] = 0     # シンバルの金は色味を捨て、水色の階調だけにする
    out = t + chroma * k[..., None]
    # 明部をさらに白へ飛ばす
    hi = np.clip((L - .78) / .14, 0, 1)[..., None]
    return np.clip(out + (1 - out) * hi * .7, 0, 1)


# A：演奏者
a = load(ART / 'a2.png')
al = cutout_white(a, .955)
save_rgba(pale(a, gold_box=(0, 0, .5, .34)), al, G / 'a_drum.png')

# C：跳ぶ人物の影（下端の地面の線は落とす）
c = load(ART / 'c1.png')
al = cutout_white(c, .88)
al[int(c.shape[0] * .9):] = 0
lab, n = nd.label(al > .5)
big = np.argmax(nd.sum(np.ones_like(al), lab, range(1, n + 1))) + 1
al = nd.binary_fill_holes(lab == big).astype(np.float32)          # 一番大きい塊だけ（足元の砂粒を落とす）
al = nd.gaussian_filter(al, .7)
rgb = np.broadcast_to(hx('#0633D6'), c.shape).copy()
rgb, al = trim(rgb, al)
save_rgba(rgb, al, G / 'c_sil.png')

# F：写真機の2色版
f = load(ART / 'f1.png')
f[370:408, 430:614] = f[390, 425]          # 生成された偽の銘を塗り消す
al = cutout_white(f, .86)
body = nd.binary_closing(al > .5, iterations=6)                  # 細い隙間を閉じてから穴を埋める（銀の面を抜かない）
body = nd.binary_fill_holes(body)
al = np.maximum(al, nd.binary_erosion(body, iterations=6).astype(np.float32))
L = levels(luma(f), .04, .94)
rgb = ramp(L, [(0, '#0526B0'), (.45, '#0A4FD0'), (.8, '#BFEFFF'), (1, '#FFFFFF')])
rgb, al = trim(rgb, al)
save_rgba(rgb, al, G / 'f_cam.png')

# G：ヘッドホン（左の長い影は落とし、ヘッドバンドの内側の白も抜く）
h = load(ART / 'f2.png')
# 地は真っ白ではない淡い灰なので、左上の地の色に近く、縁とつながる所を抜く
nearbg = np.abs(h - h[20, 20]).max(2) <= 14 / 255
lab, _ = nd.label(nearbg)
edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
al = 1 - nd.gaussian_filter(np.isin(lab, list(edge)).astype(np.float32), .8)
al[:, :286] = 0
near = np.abs(h - h[20, 20]).max(2) <= 7 / 255
lab, _ = nd.label(nd.binary_erosion(near, iterations=2))
seed = lab[380, 580]
assert seed
al[nd.binary_dilation(lab == seed, iterations=3, mask=near)] = 0
rgb, al = trim(pale(h, keep=.6), al)
save_rgba(rgb, al, G / 'g_hp.png')


def sq_shadow(alpha_png, out, color, period=9, fill=.55):
    """人影の形を四角の網点で塗った「ずらす影」の版。"""
    im = Image.open(alpha_png)
    al = np.asarray(im).astype(np.float32)[..., 3] / 255
    y, x = np.mgrid[0:al.shape[0], 0:al.shape[1]]
    s = int(period * fill)
    dots = ((x % period) < s) & ((y % period) < s)
    rgb = np.broadcast_to(hx(color), al.shape + (3,))
    save_rgba(rgb, al * dots, out)


sq_shadow(G / 'a_drum.png', G / 'a_shadow.png', '#0A74F5', 10, .5)
sq_shadow(G / 'c_sil.png', G / 'c_shadow.png', '#0A74F5', 9, .55)
print('ok')
