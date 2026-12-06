"""赤差しモノクロ劇画：素材の下ごしらえ。python tools/prep.py（examples/art の絵から examples/g を作る）
素材の絵は ComfyUI の生成物（examples/art の a1・b2・c2・d3・d1・f2）。
- 墨 #120F0E と紙 #FBFAF7 の2色、中間の灰は45度の網点、線は網点にせず残す（common/imgtools.manga）。
- 赤は瞳だけ（F は机の林檎だけ）。a1 のネクタイ・髪留め・爪の赤は灰に戻す。
- 赤を残す所は元の絵の座標で決めてから、絵と一緒に切り出す。
"""
import sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from imgtools import load, save, crop, luma, levels, manga, ink_paper, red_mask, hx

ART = HERE.parent / 'examples' / 'art'
G = HERE.parent / 'examples' / 'g'
G.mkdir(exist_ok=True)
RED = ['#1E0608', '#8A2532', '#C8414E']   # 暗・中・明（style.md の瞳の赤 #873038 を中に）


def red_ramp(L):
    c = [hx(x) for x in RED]
    return np.dstack([np.interp(L, [0, .5, 1], [k[i] for k in c]) for i in range(3)])


def disc(shape, cx, cy, rx, ry, feather=2.0):
    h, w = shape
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    d = np.sqrt(((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2)
    return np.clip((1 - d) * min(rx, ry) / feather, 0, 1)


def board(img, box, size, red, period=6.0, black=.15, white=.86, gamma=1.0):
    """img と red（元の絵と同じ大きさの 0〜1）を同じ枠で切り出し、網点と赤を付ける。"""
    rgb = crop(img, box, size)
    m = crop(np.repeat(red[..., None], 3, 2), box, size)[..., 0]
    Lf = luma(img)   # 明るさの幅は元の絵全体で測る（小さく切り出したコマが白く飛ばないように）
    L = levels(luma(rgb), np.percentile(Lf, 1), np.percentile(Lf, 99.5), gamma)
    out = ink_paper(manga(L, period=period, black=black, white=white))
    rl = np.clip(luma(rgb) * 1.6, 0, 1)
    col = red_ramp(rl)
    col = np.where((luma(rgb) > .82)[..., None], hx('#FBFAF7'), col)   # ごく明るい光は紙のまま
    return out + (col - out) * m[..., None]


# A：俯瞰の密画を全面に（1920x1080）と、瞳の大写しのコマ（560x330）
a1 = load(ART / 'a1.png')
ra = red_mask(a1, [(.588, .248, .634, .320), (.660, .356, .704, .430)])
save(board(a1, (0, 0, 1, 1), (1920, 1080), ra, period=6.5, white=.92), G / 'a_main.png')
save(board(a1, (.585, .235, .715, .445), (560, 330), ra, period=5.0, white=.92), G / 'a_eye.png')

# B：片目の大写し（コマ 984x1010）。灰の瞳の虹彩だけに赤を差す（虹彩：中心 (490,668)、半径 165、896x1152）
b2 = load(ART / 'b2.png')
iris = disc(b2.shape[:2], 490, 668, 160, 160, 3) * np.clip((luma(b2) - .06) / .12, 0, 1)   # 瞳孔の黒は墨のまま
save(board(b2, (.03, .16, .97, .98), (984, 1010), iris.astype(np.float32)), G / 'b_eye.png')

# C：影の顔を横長のコマに（1080x560）
c2 = load(ART / 'c2.png')
save(board(c2, (.08, .0, .95, 1.0), (1080, 560), red_mask(c2, [(.330, .170, .420, .295), (.640, .290, .730, .395)])), G / 'c_face.png')

# D：目のコマ（1000x520）と、走者（白地。コマ 1000x1040）
d3 = load(ART / 'd3.png')
save(board(d3, (.06, .16, .82, .82), (1000, 520), red_mask(d3, [(.585, .405, .712, .610), (.172, .355, .283, .540)]), period=5.5), G / 'd_eyes.png')
d1 = load(ART / 'd1.png')
run = board(d1, (.04, .02, .96, .98), (1000, 1040), red_mask(d1, [(.245, .205, .275, .255)], .1), period=5.5, white=.82)
# 白地のうち外とつながる所だけ透明にする（集中線を体の上に通さないため）
from scipy import ndimage as nd
wh = luma(run) > .95
lab, _ = nd.label(wh)
edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
bg = nd.binary_erosion(np.isin(lab, list(edge)), iterations=1)
alpha = 1 - nd.gaussian_filter(bg.astype(np.float32), .7)
from PIL import Image
Image.fromarray((np.dstack([run, alpha]) * 255 + .5).astype(np.uint8), 'RGBA').save(G / 'd_run.png')

# F：書庫の俯瞰を全面に（1080x1350）。机の林檎だけ赤（林檎：中心 (497,1122)、半径 33x37、896x1344）
f2 = load(ART / 'f2.png')
apple = disc(f2.shape[:2], 497, 1122, 33, 37, 2) * (luma(f2) < .8)
save(board(f2, (0, .07, 1, .93), (1080, 1350), apple.astype(np.float32), period=5.0, black=.18), G / 'f_lib.png')
print('ok')
