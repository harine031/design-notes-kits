"""生成した素材の後処理（切り抜き・階調の割り当て）。"""
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage

def hexrgb(h):
    return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32)

def bg_mask(im, tol=12, grow=1, seal=3):
    """画像の縁で最も多い色に近く、縁につながった画素を背景とみなす。戻り値は前景のアルファ。
    seal は線の切れ目から顔などの白へ漏れないようにする幅（画素）。"""
    a = np.asarray(im.convert('RGB'), np.float32)
    border = np.concatenate([a[:6].reshape(-1, 3), a[:, :6].reshape(-1, 3), a[:, -6:].reshape(-1, 3)])
    keys, cnt = np.unique((border // 6).astype(np.int32), axis=0, return_counts=True)
    corner = border[((border // 6).astype(np.int32) == keys[cnt.argmax()]).all(1)].mean(0)
    near = np.abs(a - corner).max(2) <= tol
    core = ndimage.binary_erosion(near, iterations=seal, border_value=1) if seal else near
    lab, _ = ndimage.label(core)
    edge = set(np.unique(np.concatenate([lab[0], lab[:, 0], lab[:, -1]]))) - {0}  # 下の辺は体が切れているので数えない
    bg = np.isin(lab, list(edge))
    if seal: bg = ndimage.binary_dilation(bg, iterations=seal, mask=near)
    if grow: bg = ndimage.binary_dilation(bg, iterations=grow)
    return Image.fromarray((~bg * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.7))

def tones(im, stops):
    """明るさで段に分けて指定色にする。stops: [(上限の明るさ, '#色'), …]（最後は256）。境目はわずかに混ぜる。"""
    lum = np.asarray(im.convert('L'), np.float32)
    out = np.zeros(lum.shape + (3,), np.float32) + hexrgb(stops[0][1])
    prev = stops[0]
    for cur in stops[1:]:
        w = np.clip((lum - prev[0]) / 10 + 0.5, 0, 1)[..., None]
        out = out * (1 - w) + hexrgb(cur[1]) * w
        prev = cur
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))

def duotone(im, dark, light, lo=0, hi=255, gamma=1.0):
    lum = np.clip((np.asarray(im.convert('L'), np.float32) - lo) / (hi - lo), 0, 1) ** gamma
    out = hexrgb(dark) + (hexrgb(light) - hexrgb(dark)) * lum[..., None]
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))

def cut(src, dst, stops=None, tol=12, trim=True, grow=1, seal=3):
    im = Image.open(src).convert('RGB')
    alpha = bg_mask(im, tol, grow, seal)
    col = tones(im, stops) if stops else im
    col = col.convert('RGBA'); col.putalpha(alpha)
    if trim: col = col.crop(alpha.point(lambda v: 255 if v > 20 else 0).getbbox())
    col.save(dst)

def silhouette(src, dst, color, tol=12):
    im = Image.open(src).convert('RGB')
    alpha = bg_mask(im, tol, 0)
    out = Image.new('RGBA', im.size, tuple(int(v) for v in hexrgb(color)) + (255,))
    out.putalpha(alpha)
    out.crop(alpha.point(lambda v: 255 if v > 20 else 0).getbbox()).save(dst)
