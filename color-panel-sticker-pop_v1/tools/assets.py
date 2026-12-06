"""素材の後処理：白背景の人物と生き物を切り抜き、元の太い線に寄せて外周へ黒い線を足す。"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image
from scipy import ndimage
sys.path.insert(0, str(Path(__file__).resolve().parent))
from post import cut, hexrgb
HERE = Path(__file__).resolve().parents[1] / 'examples' / 'art'

def holes(name, boxes, tol=7):
    """髪の内側に閉じて残った白地を指定の範囲だけ抜く。"""
    im = np.array(Image.open(HERE / f'{name}_cut.png').convert('RGBA'))
    near = np.abs(im[..., :3].astype(np.int16) - 253).max(2) <= tol
    for x0, y0, x1, y1 in boxes:
        m = np.zeros_like(near); m[y0:y1, x0:x1] = near[y0:y1, x0:x1]
        lab, n = ndimage.label(ndimage.binary_opening(m, iterations=1))
        for i in range(1, n + 1):
            r = lab == i
            if r.sum() > 150: im[..., 3][ndimage.binary_dilation(r, iterations=1)] = 0
    Image.fromarray(im, 'RGBA').save(HERE / f'{name}_cut.png')

def outline(name, px=4, color='#1f1a20'):
    """切り抜きの外周に太い線を足す。"""
    im = Image.open(HERE / f'{name}_cut.png').convert('RGBA')
    im2 = Image.new('RGBA', (im.width + px * 4, im.height + px * 4))
    im2.paste(im, (px * 2, px * 2))
    a = np.asarray(im2)[..., 3] > 110
    yy, xx = np.ogrid[-px:px + 1, -px:px + 1]
    d = ndimage.binary_dilation(a, structure=xx * xx + yy * yy <= px * px)
    base = np.zeros((im2.height, im2.width, 4), np.uint8)
    base[..., :3] = hexrgb(color).astype(np.uint8)
    base[..., 3] = (ndimage.gaussian_filter(d.astype(np.float32), .7) * 255).astype(np.uint8)
    out = Image.fromarray(base, 'RGBA'); out.alpha_composite(im2)
    out.save(HERE / f'{name}_cut.png')

if __name__ == '__main__':
    for n, tol, px in [('a1', 12, 6), ('a2', 12, 6), ('b1', 13, 6), ('c1', 12, 6), ('c2', 11, 6), ('d3', 10, 7), ('m1', 12, 6), ('m2', 12, 6), ('m3', 12, 6), ('m4', 12, 6)]:
        cut(HERE / f'{n}.png', HERE / f'{n}_cut.png', tol=tol, seal=2)
        outline(n, px, '#120c14')
