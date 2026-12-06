"""くすみオリーブの静物明朝：素材の下ごしらえ。python tools/prep.py（examples/art の絵から examples/g を作る）
素材の絵は ComfyUI の生成物（examples/art の r1〜r4）。紙の目はコードで描く。
- 全部の絵を同じ処理にかける：明るさを墨緑〜オリーブ灰〜生成りの階調へ置き換え、色味は2割だけ残す。
  暗い側だけに揺れた斜線（鉛筆のハッチ）、輪郭に墨、紙のむら。
- A：窓辺の机（横長）、B：映写機、C：譜面台と丸椅子の部屋、D：窓辺の椅子。
"""
import sys
from pathlib import Path
import numpy as np
from scipy import ndimage as nd
HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
from imgtools import load, save, crop, luma, hx

ART = HERE.parent / 'examples' / 'art'
G = HERE.parent / 'examples' / 'g'
G.mkdir(exist_ok=True)

STOPS = [(0, '#1E1F1C'), (.22, '#3A3B34'), (.46, '#746D5B'), (.7, '#9C9486'), (.86, '#B2AA9C'), (1, '#E6DFD0')]


def grade(a, gamma=1., keep=.2, seed=1, hatch=.56):
    L = np.clip(luma(a), 0, 1) ** gamma
    xs = [s for s, _ in STOPS]
    cols = [hx(c) for _, c in STOPS]
    tone = np.stack([np.interp(L, xs, [c[i] for c in cols]) for i in range(3)], -1)
    flat = nd.median_filter(a, (3, 3, 1))
    chroma = flat - luma(flat)[..., None]
    out = tone + chroma * keep
    r = np.random.default_rng(seed)
    h, w = L.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    wob = nd.gaussian_filter(r.standard_normal((h, w)), 14); wob /= wob.std()
    # 鉛筆の斜線：二方向。暗いほど濃く、途切れながら引く
    gate = nd.gaussian_filter(r.standard_normal((h, w)), 2.6); gate /= gate.std()
    shade = nd.gaussian_filter(L, 2.2)
    s1 = (((xx * .78 + yy + wob * 3.4) % 7.5) < 1.4) & (gate > -.6) & (shade < hatch)
    s2 = (((xx * -.6 + yy + wob * 2.6) % 9) < 1.2) & (gate > .2) & (shade < hatch * .55)
    out[s1] *= .76
    out[s2] *= .82
    # 輪郭の墨
    soft = nd.gaussian_filter(L, 1.1)
    edge = np.hypot(nd.sobel(soft, 0), nd.sobel(soft, 1))
    ink = np.clip((edge - .26) / .5, 0, 1)[..., None] * .7
    out = out * (1 - ink) + hx('#20201D') * ink
    # 紙のむら
    m = nd.gaussian_filter(r.standard_normal((h, w)), 10); m /= m.std()
    out *= (1 + .024 * m)[..., None]
    return np.clip(out, 0, 1)


def paper(w, h, seed=11):
    """画用紙の凹凸（overlay 用の中間灰）。"""
    r = np.random.default_rng(seed)
    n = nd.gaussian_filter(r.standard_normal((h, w)), (1.3, 2.1)); n /= n.std()
    e = n - np.roll(n, (3, 2), (0, 1))
    m = nd.gaussian_filter(r.standard_normal((h, w)), 40); m /= m.std()
    v = .5 + .066 * e + .016 * m
    return np.repeat(np.clip(v, 0, 1)[..., None], 3, 2)


save(grade(crop(load(ART / 'r1.png'), (0, .16, 1, .96), (1920, 1080)), 1.08, seed=1), G / 'a_desk.jpg')
save(grade(crop(load(ART / 'r2.png'), (0, 0, 1, 1), (1080, 1350)), .86, seed=2), G / 'b_proj.jpg')
save(grade(crop(load(ART / 'r3.png'), (0, 0, 1, 1), (1080, 1080)), 1.04, seed=3), G / 'c_room.jpg')
save(grade(crop(load(ART / 'r4.png'), (0, 0, 1, 1), (1080, 1920)), .96, seed=4), G / 'd_chair.jpg')
save(paper(1920, 1920), G / 'paper.png')
print('ok')
