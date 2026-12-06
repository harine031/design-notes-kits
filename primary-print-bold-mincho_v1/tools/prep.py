"""原色版画と太明朝：素材の下ごしらえ。python tools/prep.py（examples/art の絵から examples/g を作る）
素材の絵は ComfyUI の生成物（examples/art の b・d・j・k・nx）。
水彩の地はコードで描く（生成ではない）。
- B：噺家の線画を切り抜き、明るさを漆黒〜紙の薄紅の段へ置き換える（網点つき）。
- C：恐竜の頭骨・クラゲ・アンコウを切り抜き、黄の一色刷りへ。
- D：手を差し出す人を夕景の紅の版へ。地は桃赤の水彩と、水平線より下の水面の筆致。
- E：紅の水彩の地。
- G：クラゲを紙の薄紅の線画へ（漆黒の地用）。
"""
import sys
from pathlib import Path
import numpy as np
from scipy import ndimage as nd
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from imgtools import load, save, save_rgba, luma, hx

ART = HERE.parent / 'examples' / 'art'
G = HERE.parent / 'examples' / 'g'
G.mkdir(exist_ok=True)


def edge_bg(mask):
    lab, _ = nd.label(mask)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    return np.isin(lab, list(edge))


def cutout(a, thr=.86, close=2, bottom=True, holes=None):
    """明るい地を縁から抜く。close で細い線のすき間を閉じてから探す（傘の内側を守る）。
    holes=(y0, 最小面積)：y0 より下で閉じた大きな明るい面も抜く（足の間）。"""
    light = a.min(2) > thr
    m = nd.binary_erosion(light, iterations=close, border_value=1)
    if not bottom:
        m = np.vstack([m, np.zeros((1, m.shape[1]), bool)])
    bg = edge_bg(m)[:a.shape[0]]
    if holes:
        y0, amin = holes
        lab, n = nd.label(m)
        sizes = nd.sum(np.ones(m.shape), lab, range(1, n + 1))
        for i in np.where(sizes > amin)[0] + 1:
            ys = np.where(lab == i)[0]
            if ys.min() > y0:
                bg |= lab == i
    bg = nd.binary_dilation(bg, iterations=close + 1, mask=a.min(2) > thr - .1)
    fg = ~bg
    lab, n = nd.label(fg)
    sizes = nd.sum(np.ones(fg.shape), lab, range(1, n + 1))
    fg = np.isin(lab, np.where(sizes > sizes.max() * .004)[0] + 1)
    return nd.gaussian_filter(fg.astype(np.float32), .6)


def trimbox(al, pad=4):
    ys, xs = np.where(al > .05)
    return slice(max(ys.min() - pad, 0), ys.max() + pad), slice(max(xs.min() - pad, 0), xs.max() + pad)


def duo(a, stops, gamma=1., tone=0, amt=.22):
    """明るさを色の段へ。tone>0 で中間調に45度の網点を入れる。"""
    L = luma(a) ** gamma
    if tone:
        yy, xx = np.mgrid[0:L.shape[0], 0:L.shape[1]]
        dots = np.cos((xx + yy) / tone * np.pi) * np.cos((xx - yy) / tone * np.pi)
        mid = np.clip(1 - np.abs(L - .55) / .32, 0, 1)
        L = np.clip(L + dots * mid * amt, 0, 1)
    xs = [s for s, _ in stops]
    cols = [hx(c) for _, c in stops]
    return np.stack([np.interp(L, xs, [c[i] for c in cols]) for i in range(3)], -1)


def fbm(h, w, seed, cells=(160, 60, 22), amps=(1, .5, .25)):
    r = np.random.default_rng(seed)
    out = np.zeros((h, w))
    for c, a in zip(cells, amps):
        g = r.random((h // c + 3, w // c + 3))
        out += nd.zoom(g, c, order=3)[:h, :w] * a
    return (out - out.min()) / (out.max() - out.min())


def watercolor(w, h, top, bot, blobs, seed, sea=None):
    """水彩の地：上下の移りに、揺れた輪郭の色溜まり（縁が濃い）を重ね、紙の目を足す。"""
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    t = (yy / h)[..., None]
    im = hx(top) * (1 - t) + hx(bot) * t
    wx = (fbm(h, w, seed) - .5) * 220
    wy = (fbm(h, w, seed + 1) - .5) * 220
    for x, y, rx, ry, col, a in blobs:
        d = np.hypot((xx + wx - x) / rx, (yy + wy - y) / ry)
        body = np.clip((1.05 - d) / .25, 0, 1)
        rim = np.clip(1 - np.abs(d - .95) / .1, 0, 1)            # 乾いた縁の濃さ
        m = np.clip((body * .75 + rim * .35) * a, 0, 1)[..., None]
        im = im * (1 - m) + hx(col) * m
    if sea:
        r = np.random.default_rng(seed + 9)
        im[sea:] *= .82
        for _ in range(2400):
            y = int(sea + (r.random() ** 1.5) * (h - sea - 4)); x = int(r.random() * w)
            L = int(10 + r.random() * 120 * (y - sea) / (h - sea) + 8)
            im[y:y + 1 + (y - sea) // 380, x:x + L] += r.uniform(-.16, .2)
        im[sea - 1:sea + 2] *= .7
    grain = fbm(h, w, seed + 5, (3, 9, 40), (1, .6, .5))[..., None]
    return np.clip(im + (grain - .5) * .09, 0, 1)


PAPER = [(0, '#0B070A'), (.42, '#6F5C66'), (.78, '#E0CBD3'), (1, '#F2DEE6')]
YELLOW = [(0, '#1C1008'), (.33, '#7A520E'), (.68, '#D4B21C'), (1, '#FAEE72')]

# B：噺家（右と下で切れる胸像）
b = load(ART / 'b.png')
al = cutout(b, .88, 1, bottom=False)
yy = np.linspace(0, 1, b.shape[0])[:, None]
al = al * np.clip((1 - yy) / .1, 0, 1)                  # 下は闇へ消える
save_rgba(duo(b, PAPER, 1., 5), al, G / 'b_paper.png')

# C：標本三点（黄の版）
for name, src, kw in (('c_rex', 'k.png', {}), ('c_jelly', 'j.png', {'holes': (330, 400)}), ('c_angler', 'nx.png', {'thr': .74})):
    a = load(ART / src)
    al = cutout(a, close=2, **kw)
    sl = trimbox(al)
    save_rgba(duo(a[sl], YELLOW, 1.1, 5), al[sl], G / f'{name}.png')

# G：クラゲ（紙色の線画）
j = load(ART / 'j.png')
al = cutout(j, close=2, holes=(330, 400))
sl = trimbox(al)
save_rgba(duo(j[sl], PAPER, 1., 5, .16), al[sl], G / 'g_jelly.png')

# D：手を差し出す人（夕景の紅の版）と水彩の空
d = load(ART / 'd.png')
al = cutout(d, .9, 1)
sl = trimbox(al)
DUSK = [(0, '#180828'), (.33, '#5C126E'), (.62, '#C41E64'), (.86, '#FF7070'), (1, '#FFD2C2')]
save_rgba(duo(d[sl], DUSK, 1., 4, .16), al[sl], G / 'd_girl.png')
save(watercolor(1080, 1920, '#ECA0BE', '#D66080', [
    (170, 200, 540, 340, '#D61878', .9), (900, 110, 480, 280, '#702A96', .85), (980, 560, 340, 300, '#EC4260', .75),
    (520, 820, 640, 280, '#FFD6BE', .95), (560, 930, 320, 150, '#FFF6E8', .95), (60, 780, 260, 220, '#AA1E64', .7),
    (180, 1760, 560, 320, '#821A4C', .85), (940, 1620, 420, 380, '#601C6C', .8)], 33, sea=1040), G / 'd_sky.jpg')

# E：紅の水彩の地
save(watercolor(1920, 1080, '#780618', '#960C20', [
    (60, 300, 340, 620, '#28060E', .9), (1880, 700, 380, 640, '#B03814', .8), (960, 520, 820, 560, '#B21446', .75),
    (1700, 80, 420, 240, '#A4386B', .85), (260, 1040, 520, 260, '#3C0814', .85), (1300, 980, 380, 200, '#5A0A22', .7)], 57), G / 'e_red.jpg')
print('ok')
