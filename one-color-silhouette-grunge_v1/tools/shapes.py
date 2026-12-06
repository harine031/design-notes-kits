"""スクリプトで描く形（自転車の影絵）。"""
import math
from PIL import Image, ImageDraw


def bicycle(size=1600):
    """スクリプトで描く自転車の影絵（白地に黒）"""
    im = Image.new('L', (size, int(size * 0.62)), 255); d = ImageDraw.Draw(im)
    u = size / 100.0
    P = lambda x, y: (x * u, y * u)
    rw = 17 * u; rear, front = P(22, 40), P(78, 40)
    for cx, cy in (rear, front):
        d.ellipse([cx - rw, cy - rw, cx + rw, cy + rw], outline=0, width=int(2.6 * u))
        for k in range(14):
            a = math.pi * k / 7 + 0.2
            d.line([cx, cy, cx + rw * math.cos(a), cy + rw * math.sin(a)], fill=0, width=max(2, int(0.28 * u)))
        d.ellipse([cx - 2 * u, cy - 2 * u, cx + 2 * u, cy + 2 * u], fill=0)
    bb, seat, head, bar = P(45, 41), P(38, 13), P(70, 15), P(72, 9)
    T = int(2.4 * u)
    for a, b in ((rear, bb), (bb, seat), (seat, rear), (seat, head), (bb, head), (head, front)):
        d.line([a, b], fill=0, width=T)
    for p in (bb, seat, head, rear, front): d.ellipse([p[0] - T / 2, p[1] - T / 2, p[0] + T / 2, p[1] + T / 2], fill=0)
    d.line([head, bar], fill=0, width=T)                                   # ステム
    d.line([P(66, 8.5), P(79, 8.5)], fill=0, width=int(2.2 * u))           # ハンドル
    d.arc([P(74, 8.5)[0], P(74, 8.5)[1], P(84, 18)[0], P(84, 18)[1]], -90, 80, fill=0, width=int(2.2 * u))  # ドロップ
    d.line([seat, P(36.5, 7)], fill=0, width=T)                             # シートポスト
    d.polygon([P(28, 4.5), P(44, 5.5), P(43.5, 8), P(30, 8.3)], fill=0)     # サドル
    d.ellipse([bb[0] - 5 * u, bb[1] - 5 * u, bb[0] + 5 * u, bb[1] + 5 * u], fill=0)   # チェーンリング
    d.line([bb, P(52, 50)], fill=0, width=int(1.8 * u)); d.line([P(49, 50.3), P(56, 50.3)], fill=0, width=int(1.8 * u))
    d.line([bb, P(39, 33)], fill=0, width=int(1.8 * u)); d.line([P(35, 32.7), P(42, 32.7)], fill=0, width=int(1.8 * u))
    return im
