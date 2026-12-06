"""巨大明朝のモノクロ：素材の下ごしらえ。python tools/prep.py（examples/art の絵から examples/g を作る）
素材の絵は ComfyUI の生成物（examples/art の bg1・bg2・bg3・ch1・ch2）。
- 背景：魚眼（樽型）に歪め、墨 #0E0A0C〜紙 #FAF9F8 の灰の階調へ。
- 人物：白地を抜き、灰の階調へ。赤紫 #D14ABC は瞳だけ（ヘッドホンの赤紫は灰に戻す）。暗い服に紫灰 #8A7788 の網点をうっすら。
"""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from imgtools import load, save, save_rgba, crop, luma, levels, hx, fisheye, cutout_white, red_mask, screen

ART = HERE.parent / 'examples' / 'art'
G = HERE.parent / 'examples' / 'g'
G.mkdir(exist_ok=True)
INK, PAPER, PURP, MAG = hx('#0E0A0C'), hx('#FAF9F8'), hx('#8A7788'), hx('#D14ABC')


def gray(L):
    return INK + (PAPER - INK) * L[..., None]


def bg(name, size, k, zoom, gamma=1.0, center=(.5, .5)):
    a = fisheye(load(ART / f'{name}.png'), size, k, zoom, center)
    return gray(levels(luma(a), gamma=gamma))


def person(name, eyes, box, size, flip=False):
    a = load(ART / f'{name}.png')
    # 赤紫を拾う：赤と青が緑より強い所（瞳の箱の中だけ）
    mag = np.clip((np.minimum(a[..., 0], a[..., 2] + .25) - a[..., 1] - .18) / .15, 0, 1)
    ebox = np.zeros(mag.shape, np.float32)
    for x0, y0, x1, y1 in eyes:
        ebox[int(y0 * a.shape[0]):int(y1 * a.shape[0]), int(x0 * a.shape[1]):int(x1 * a.shape[1])] = 1
    m = mag * ebox
    al = cutout_white(a, .975)
    L = levels(luma(a), gamma=1.05)
    rgb = gray(L)
    # 暗い服にだけ紫灰の網点（顔より下・暗い所・線ではない所）
    dark = np.clip((.22 - luma(a)) / .1, 0, 1)
    yy = np.mgrid[0:a.shape[0], 0:a.shape[1]][0] / a.shape[0]
    dark *= np.clip((yy - .5) / .08, 0, 1)
    dots = (screen(L.shape, 5.0, 45) < .32).astype(np.float32)
    rgb = rgb + (PURP * .62 - rgb) * (dark * dots * .55)[..., None]
    # 瞳：元の明るさで赤紫の階調
    eye = a + (MAG * (luma(a)[..., None] / .42) - a) * .7   # 元の描き分けを残して #D14ABC へ寄せる
    eye = np.clip(eye, 0, 1)
    rgb = rgb + (eye - rgb) * m[..., None]
    out = np.dstack([rgb, al])
    if flip:
        out = out[:, ::-1]
    c = crop(out, box, size)
    return c[..., :3], c[..., 3]


save(bg('bg1', (1920, 1080), .55, 1.05), G / 'a_bg.jpg')
rgb, al = person('ch1', [(.555, .31, .615, .372), (.327, .405, .392, .45)], (.0, .0, 1, 1), (1024, 1152))
save_rgba(rgb, al, G / 'a_ch.png')
save(bg('bg2', (1000, 1000), .9, 1.15), G / 'b_win.jpg')
rgb, al = person('ch2', [(.36, .415, .44, .476), (.649, .446, .728, .5)], (.0, .0, 1, 1), (1024, 1152), flip=True)
save_rgba(rgb, al, G / 'c_ch.png')
save(bg('bg3', (1080, 1920), .7, 1.1, gamma=1.1), G / 'd_bg.jpg')
print('ok')
