"""素材の下ごしらえの部品。素材の絵はそのまま使い、切り出し・色・網点だけ作る。"""
import numpy as np
from PIL import Image, ImageFilter


def hx(c):
    return np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32) / 255


def load(p):
    return np.asarray(Image.open(p).convert('RGB')).astype(np.float32) / 255


def save(a, p, q=None):
    im = Image.fromarray((np.clip(a, 0, 1) * 255 + .5).astype(np.uint8))
    if str(p).endswith('.jpg'):
        im.save(p, quality=q or 93)
    else:
        im.save(p)


def crop(img, box, size):
    """box=(x0,y0,x1,y1) は 0〜1。縦横比は size に合わせて box の中心から広げ直す。"""
    h, w = img.shape[:2]
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) / 2 * w, (y0 + y1) / 2 * h
    bw = (x1 - x0) * w
    bh = bw * size[1] / size[0]
    if bh > (y1 - y0) * h * 1.001:
        bh = (y1 - y0) * h; bw = bh * size[0] / size[1]
    bw, bh = min(bw, w), min(bh, h)
    l, t = min(max(cx - bw / 2, 0), w - bw), min(max(cy - bh / 2, 0), h - bh)
    im = Image.fromarray((img * 255).astype(np.uint8)).resize(size, Image.LANCZOS, box=(l, t, l + bw, t + bh))
    return np.asarray(im).astype(np.float32) / 255


def luma(a):
    return a[..., :3] @ np.array([.299, .587, .114], np.float32)


def levels(L, lo=None, hi=None, gamma=1.0):
    lo = np.percentile(L, 1) if lo is None else lo
    hi = np.percentile(L, 99.5) if hi is None else hi
    return np.clip((L - lo) / (hi - lo), 0, 1) ** gamma


def screen(shape, period=6.0, angle=45.0):
    """網点の閾値（0〜1）。丸い点が並ぶ AM スクリーン。"""
    h, w = shape
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    t = np.deg2rad(angle)
    u = (x * np.cos(t) + y * np.sin(t)) / period
    v = (-x * np.sin(t) + y * np.cos(t)) / period
    d = (np.cos(2 * np.pi * u) + np.cos(2 * np.pi * v)) / 4 + .5
    return d


def manga(L, period=6.0, angle=45.0, black=.16, white=.86, edge=.06, soft=.9):
    """墨と紙の2値＋網点。暗部は墨ベタ、明部は紙、中間は網点。線（局所の差が大きい所）は網点にせずそのまま2値で残す。
    返り値は 0（墨）〜1（紙）の濃度。soft は網点の縁のなめらかさ（px）。"""
    blur = np.asarray(Image.fromarray((L * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2.2))).astype(np.float32) / 255
    line = np.abs(L - blur) > edge
    tone = np.clip((L - black) / (white - black), 0, 1)
    s = screen(L.shape, period, angle)
    dots = np.clip((tone - s) / (soft / period) + .5, 0, 1)
    hard = np.clip((L - .5) / .08 + .5, 0, 1)
    out = np.where(line, hard, dots)
    out = np.where(L < black, np.clip(L / black * .0, 0, 1), out)
    out = np.where(L > white, 1.0, out)
    return out


def ink_paper(v, ink='#120F0E', paper='#FBFAF7'):
    i, p = hx(ink), hx(paper)
    return i + (p - i) * v[..., None]


def fisheye(img, size, k=.35, zoom=1.0, center=(.5, .5)):
    """魚眼（樽型）に歪めて size へ。k が大きいほど端が丸く縮む。zoom>1 で寄る。"""
    from scipy import ndimage as nd
    W, H = size
    h, w = img.shape[:2]
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    nx, ny = (x - W / 2) / (max(W, H) / 2), (y - H / 2) / (max(W, H) / 2)
    r2 = nx * nx + ny * ny
    M = max(W, H) / 2
    s = max(w / W, h / H)   # 元の絵で画面を覆う倍率
    # 四隅が元の絵の内側に収まる倍率を求め、それ以上に寄る（鏡写しの縁を出さない）
    cx_, cy_ = W / 2 / M, H / 2 / M
    f_c = 1 + k * (cx_ * cx_ + cy_ * cy_)
    need = max(f_c * cx_ * M * s / (min(center[0], 1 - center[0]) * w), f_c * cy_ * M * s / (min(center[1], 1 - center[1]) * h))
    f = (1 + k * r2) / (zoom * max(1.0, need) * 1.002)
    sx = center[0] * w + nx * f * M * s
    sy = center[1] * h + ny * f * M * s
    out = np.dstack([nd.map_coordinates(img[..., c], [sy, sx], order=1, mode='reflect') for c in range(img.shape[2])])
    return out


def cutout_white(rgb, thr=.93, feather=.8):
    """白地のうち外とつながる所を透明にした alpha を返す。"""
    from scipy import ndimage as nd
    wh = luma(rgb) > thr
    lab, _ = nd.label(wh)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bg = np.isin(lab, list(edge))
    bg = nd.binary_opening(bg, iterations=1)
    a = 1 - nd.gaussian_filter(bg.astype(np.float32), feather)
    return np.clip(a, 0, 1)


def save_rgba(rgb, a, p):
    Image.fromarray((np.dstack([np.clip(rgb, 0, 1), np.clip(a, 0, 1)]) * 255 + .5).astype(np.uint8), 'RGBA').save(p)


def red_mask(rgb, boxes, thr=.18):
    """boxes（0〜1）の中で赤い所だけ。返り値 0〜1。"""
    h, w = rgb.shape[:2]
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    m = np.clip((r - np.maximum(g, b) - thr) / .15, 0, 1)
    keep = np.zeros((h, w), np.float32)
    for x0, y0, x1, y1 in boxes:
        keep[int(y0 * h):int(y1 * h), int(x0 * w):int(x1 * w)] = 1
    m = m * keep
    return np.asarray(Image.fromarray((m * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))).astype(np.float32) / 255
