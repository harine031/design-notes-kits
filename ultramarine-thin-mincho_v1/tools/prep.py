"""群青の細明朝：素材の下ごしらえ。python tools/prep.py（examples/art の絵から examples/g を作る）
素材の絵は ComfyUI の生成物（examples/art の a3・b1・c5・d1）。
- 絵は 濃紺 → 紺 → 群青 → 藤灰 → 生成り の階調へ置き換える（元の色は残さない。明るさの順だけ使う）。
- C は白地の白黒の線画を 濃紺・藤灰・生成り の3段へ置き換え、横に引いた粒を乗せる。
"""
import sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageFilter
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from imgtools import load, save, crop, luma, levels, hx

ART = HERE.parent / 'examples' / 'art'
G = HERE.parent / 'examples' / 'g'
G.mkdir(exist_ok=True)


def ramp(L, stops):
    at = [s[0] for s in stops]
    cols = [hx(s[1]) for s in stops]
    return np.dstack([np.interp(L, at, [c[i] for c in cols]) for i in range(3)])


BLUE = [(0, '#0F1426'), (.22, '#161D2D'), (.42, '#253354'), (.6, '#2628BC'), (.8, '#8A89B0'), (1, '#EFE7E8')]


def grain(shape, seed, amt=.05):
    """横に引いた粒（横方向に伸ばしたノイズ）。"""
    rng = np.random.default_rng(seed)
    n = rng.random((shape[0], shape[1] // 6 + 1)).astype(np.float32)
    n = np.asarray(Image.fromarray((n * 255).astype(np.uint8)).resize((shape[1], shape[0]), Image.BILINEAR)).astype(np.float32) / 255
    return (n - .5) * amt


def blue(img, box, size, gamma=1.0, seed=1, mix=.92):
    rgb = crop(img, box, size)
    L = levels(luma(rgb), gamma=gamma)
    t = ramp(L, BLUE)
    out = rgb + (t - rgb) * mix
    return np.clip(out + grain(L.shape, seed, .035)[..., None], 0, 1)


save(blue(load(ART / 'a3.png'), (0, 0, 1, 1), (1920, 1080), 1.0, 1), G / 'a_main.jpg')
save(blue(load(ART / 'b1.png'), (0, 0, 1, 1), (1080, 1350), 1.25, 2), G / 'b_bg.jpg')
save(blue(load(ART / 'd1.png'), (.05, .02, .95, .92), (760, 760), 1.0, 4), G / 'd_win.jpg')

# C：線画の3段化（濃紺の線、藤灰の影、生成りの紙）。横の粒で刷りのむらを出す
c = crop(load(ART / 'c5.png'), (0, 0, 1, 1), (1080, 1080))
L = levels(luma(c))
L = np.clip(L + grain(L.shape, 3, .10), 0, 1)
t = ramp(L, [(0, '#161D2D'), (.30, '#161D2D'), (.38, '#8A89B0'), (.62, '#8A89B0'), (.72, '#EFE7E8'), (1, '#EFE7E8')])
save(t, G / 'c_face.jpg')
print('ok')
