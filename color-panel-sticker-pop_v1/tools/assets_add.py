"""追加盤面の素材：食べ物と時計を切り抜き、太い黒の縁を足す。"""
from PIL import Image
from assets import HERE, cut, outline
Image.open(HERE / 'f3.png').crop((238, 0, 806, 1024)).save(HERE / 'f3c.png')
for src, n, tol in (('f1', 'f1', 9), ('f2', 'f2', 9), ('f3c', 'f3', 7), ('f4', 'f4', 9)):
    cut(HERE / f'{src}.png', HERE / f'{n}_cut.png', tol=tol, seal=2)
    outline(n, 6, '#120c14')

# ドーナツの穴の白を抜き、パンケーキの脇の切れ端を落とす
import numpy as np
from scipy import ndimage
from assets import outline
raw = Image.open(HERE / 'f2.png').convert('RGB')
cut(HERE / 'f2.png', HERE / 'f2_cut.png', tol=9, seal=2)
im = np.array(Image.open(HERE / 'f2_cut.png').convert('RGBA'))
near = np.abs(im[..., :3].astype(int) - im[..., :3][im.shape[0] // 2, im.shape[1] // 2].astype(int)).max(2) <= 9
lab, _ = ndimage.label(near); hole = lab[im.shape[0] // 2, im.shape[1] // 2]
assert near[im.shape[0] // 2, im.shape[1] // 2]
im[..., 3][ndimage.binary_dilation(lab == hole, iterations=2)] = 0
Image.fromarray(im).save(HERE / 'f2_cut.png'); outline('f2', 6, '#120c14')
cut(HERE / 'f3c.png', HERE / 'f3_cut.png', tol=7, seal=2)
im = np.array(Image.open(HERE / 'f3_cut.png').convert('RGBA'))
lab, n = ndimage.label(im[..., 3] > 60); big = 1 + np.argmax(ndimage.sum(np.ones_like(lab), lab, range(1, n + 1)))
im[..., 3][~ndimage.binary_dilation(lab == big, iterations=2)] = 0
Image.fromarray(im).save(HERE / 'f3_cut.png'); outline('f3', 6, '#120c14')
