"""ブキヴギポップ 絵無しパネル（窓の中身を文字と図形だけで作る） v2

使い方:
    python panel.py <panel.json> <出力.jpg>

画像生成も手描きの絵も使わず、円形窓の中身を「大きな文字＋同心円＋破線の輪＋網点＋帯の文字」で作る。
出来た画像を bvp.py の設定の window.image に指定する（bvp.py は window.panel があれば自動で作る）。
書き方は ../STYLE.md の「7.3 絵無しパネル」。
"""
import sys, os, math, json
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import bvp

INK = (11, 10, 12)
PAPER = (236, 232, 226)


def _c(v, theme):
    if v == "theme": return theme
    if v == "ink": return INK
    if v == "paper": return PAPER
    return bvp.hexrgb(v)


def render_panel(p):
    S = p.get("size", 1600)
    theme = bvp.hexrgb(p["theme"])
    rng = np.random.default_rng(p.get("seed", 9))
    yy, xx = np.mgrid[0:S, 0:S].astype(float)
    r = np.hypot(xx - S / 2, yy - S / 2)
    # 地：暗い灰の同心円の溝と、左上の光だまり
    gnd = p.get("ground", {})
    lx, ly = gnd.get("light", [400, 350])
    g = gnd.get("base", 22) + gnd.get("groove", 10) * (0.5 + 0.5 * np.sin(r * 2 * math.pi / gnd.get("period", 6))) \
        + gnd.get("light_amount", 30) * np.exp(-((xx - lx) ** 2 + (yy - ly) ** 2) / 4e5)
    g += rng.normal(0, 4, (S, S))
    can = Image.fromarray(np.clip(np.stack([g * .93, g * .98, g * 1.07], -1), 0, 255).astype(np.uint8)).convert("RGBA")
    d = ImageDraw.Draw(can)
    # 輪
    for rr, w, c in p.get("rings", [[700, 46, "theme"], [620, 6, "paper"], [560, 3, "paper"]]):
        d.ellipse([S / 2 - rr, S / 2 - rr, S / 2 + rr, S / 2 + rr], outline=_c(c, theme), width=w)
    dr = p.get("dashed_ring", {"r": 660, "count": 120, "on": 1.4, "width": 10})
    if dr:
        step = 360 / dr["count"]
        for i in range(dr["count"]):
            a0 = i * step
            d.arc([S / 2 - dr["r"], S / 2 - dr["r"], S / 2 + dr["r"], S / 2 + dr["r"]], a0, a0 + dr["on"], fill=PAPER, width=dr["width"])
    # 網点（右下ほど大きい）
    dots = p.get("dots", {"step": 26, "start": 1.1, "span": 0.9, "max": 9})
    if dots:
        st = dots["step"]
        for y in range(0, S, st):
            for x in range((y // st) % 2 * (st // 2), S, st):
                t = max(0, (x + y - S * dots["start"]) / (S * dots["span"]))
                if t > 0:
                    rad = 2 + dots["max"] * t
                    d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=theme)
    # 大きな文字：側面の厚み（ずらし重ね）→ 黒枠 → 表面（縦グラデーション）
    bt = p["big"]
    f = bvp.font(bt.get("font", "black"), bt["size"])
    cx, cy = S / 2 + bt.get("dx", 0), S / 2 + bt.get("dy", 40)
    side = _c(bt.get("side", "#084644"), theme)
    for k in range(bt.get("depth", 28), 0, -2):
        d.text((cx + k, cy + k), bt["text"], font=f, fill=side, anchor="mm")
    d.text((cx, cy), bt["text"], font=f, fill=INK, anchor="mm", stroke_width=bt.get("stroke", 14), stroke_fill=INK)
    m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).text((cx, cy), bt["text"], font=f, fill=255, anchor="mm")
    face = np.array(_c(bt.get("face", "paper"), theme))
    grad = np.linspace(1.15, 0.8, S)[:, None, None] * face[None, None, :] * np.ones((S, S, 3))
    can.paste(Image.fromarray(np.clip(grad, 0, 255).astype(np.uint8)).convert("RGBA"), (0, 0), m)
    # 帯の文字（黒枠の板を傾けて置く）
    for b in p.get("bands", []):
        w, h = b["w"], b["h"]
        im = Image.new("RGBA", (w, h), _c(b.get("bg", "theme"), theme)); bd = ImageDraw.Draw(im)
        bd.rectangle([0, 0, w - 1, h - 1], outline=INK, width=b.get("border", 6))
        bd.text((w / 2, h / 2), b["text"], font=bvp.font(b.get("font", "black"), b["size"]), fill=_c(b.get("fg", "ink"), theme), anchor="mm")
        can.alpha_composite(im.rotate(b.get("angle", 0), expand=True, resample=Image.BICUBIC), (b["x"], b["y"]))
    a = np.asarray(can.convert("RGB"), float) + rng.normal(0, 4, (S, S, 1))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))


if __name__ == "__main__":
    if len(sys.argv) < 3: raise SystemExit(__doc__)
    spec = json.load(open(sys.argv[1], encoding="utf-8"))
    render_panel(spec).save(sys.argv[2], quality=94)
    print("saved:", sys.argv[2])
