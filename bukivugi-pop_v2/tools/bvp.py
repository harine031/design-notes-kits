"""ブキヴギポップ（Bukivugi Pop）合成ツール v2

使い方:
    python bvp.py <spec.json> [出力.png]

spec.json の書き方は ../STYLE.md の「7. 合成ツールの設定ファイル」を参照。
必要なもの: Python 3.9+、Pillow、numpy（pip install pillow numpy）
フォントは ../fonts/ → OSのフォントフォルダーの順に探す（../fonts/README.md）。

v2：window に "panel"（panel.py の設定ファイル）を書くと、window.image が無いとき自動で作る（絵無し版）。
    設定の "mode"（genai / drawn / noart）は主役の作り方。check.py の基準の選択に使う。
"""
import sys, os, json, math, random, glob
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
INK = (0x0B, 0x0A, 0x0C)          # 主線・箱の枠・影の黒（わずかに色の付いた黒）
GRAYBOX = (0xC9, 0xCA, 0xCD)      # 箱テロップの地（白い灰）

# ---------------- フォント ----------------
FONT_DIRS = [os.path.join(HERE, "..", "fonts"),
             "C:/Windows/Fonts", os.path.expanduser("~/AppData/Local/Microsoft/Windows/Fonts"),
             "/Library/Fonts", os.path.expanduser("~/Library/Fonts"), "/System/Library/Fonts",
             "/usr/share/fonts", "/usr/local/share/fonts", os.path.expanduser("~/.fonts")]
FONT_CANDIDATES = {
    # 役割: [(ファイル名, 可変フォントの太さ or None), ...]
    "black":  [("Montserrat-Black.ttf", None), ("montserrat-900.ttf", None),
               ("Montserrat-VariableFont_wght.ttf", 900), ("Montserrat[wght].ttf", 900)],
    "thin":   [("Montserrat-Medium.ttf", None), ("montserrat-500.ttf", None),
               ("Montserrat-VariableFont_wght.ttf", 500), ("Montserrat[wght].ttf", 500)],
    "jp":     [("NotoSansJP-Black.ttf", None), ("NotoSansJP-Black.otf", None),
               ("NotoSansJP-VF.ttf", 900), ("NotoSansJP-VariableFont_wght.ttf", 900), ("NotoSansJP[wght].ttf", 900)],
    "dela":   [("DelaGothicOne-Regular.ttf", None)],
}
_found = {}
def _find(role):
    if role in _found: return _found[role]
    for name, w in FONT_CANDIDATES[role]:
        for d in FONT_DIRS:
            if not os.path.isdir(d): continue
            hits = glob.glob(os.path.join(d, "**", name), recursive=True) if d.startswith("/usr") else \
                   [p for p in [os.path.join(d, name)] if os.path.exists(p)]
            if hits:
                _found[role] = (hits[0], w); return _found[role]
    raise SystemExit(f"フォントが見つからない: {role}（../fonts/README.md の入手先から ../fonts/ に置く）")
def font(role, size):
    path, w = _find(role)
    f = ImageFont.truetype(path, size)
    if w is not None:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f

# ---------------- 部品 ----------------
def hexrgb(h):
    if isinstance(h, (list, tuple)): return tuple(h)
    h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

def text_layer(txt, f, fill, stretch=1.0):
    d = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    bb = d.textbbox((0, 0), txt, font=f)
    im = Image.new("RGBA", (bb[2] - bb[0] + 4, bb[3] - bb[1] + 4), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((2 - bb[0], 2 - bb[1]), txt, font=f, fill=fill)
    if stretch != 1: im = im.resize((int(im.width * stretch), im.height), Image.LANCZOS)
    return im

def cover(img, W, H, ax=0.5, ay=0.5):
    sc = max(W / img.width, H / img.height)
    img = img.resize((round(img.width * sc), round(img.height * sc)), Image.LANCZOS)
    x = int((img.width - W) * ax); y = int((img.height - H) * ay)
    return img.crop((x, y, x + W, y + H))

def star(d, cx, cy, r, col):
    pts = [(cx + (r if i % 2 == 0 else r * 0.28) * math.cos(math.pi / 4 * i - math.pi / 2),
            cy + (r if i % 2 == 0 else r * 0.28) * math.sin(math.pi / 4 * i - math.pi / 2)) for i in range(8)]
    d.polygon(pts, fill=col)

def _frame_half(W, H, title, name, col, name_col, tag_bg, tag_fg, star_cols, bar_col):
    """下辺と右辺の半分。数値は高さ1080基準（u倍）"""
    u = min(W, H) / 1080
    half = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(half)
    cap = int(172 * u)                                     # 大文字の高さ
    t = text_layer(title, font("black", int(cap / 0.70)), col, stretch=1.08)
    half.alpha_composite(t, (int(-20 * u), int(H - 92 * u) - int(0.02 * t.height)))  # 下側は画面外へ切れる
    nm = text_layer(name, font("black", int(260 * u)), name_col).rotate(90, expand=True)
    yb = int(H * 0.83); half.alpha_composite(nm, (W - int(127 * u), yb - nm.height))  # 見える幅127px
    top = yb - nm.height - int(30 * u); y0 = int(H * 0.11)
    for y in range(y0, max(top, y0 + 1)):                  # 幅40pxの縦グラデーションバー
        a = int(255 * ((y - y0) / max(1, top - y0)) ** 1.5)
        d.line([(W - int(84 * u), y), (W - int(44 * u), y)], fill=bar_col + (a,))
    tw, th = int(300 * u), int(72 * u)                     # 名前タグ 300x72、傾き101.6°
    tag = Image.new("RGBA", (tw, th), (0, 0, 0, 0)); td = ImageDraw.Draw(tag)
    td.rectangle([0, 0, tw - 1, th - 1], fill=tag_bg, outline=col, width=max(3, int(4 * u)))
    tl = text_layer(name, font("thin", int(44 * u)), tag_fg); tag.alpha_composite(tl, ((tw - tl.width) // 2, (th - tl.height) // 2))
    tag = tag.rotate(101.6, expand=True, resample=Image.BICUBIC)
    half.alpha_composite(tag, (W - int(65 * u) - tag.width // 2, int(H - 183 * u) - tag.height // 2))
    sx = W - int(375 * u); sy = H - int(135 * u)           # 三連の星
    for i, c in enumerate(star_cols):
        cx = sx + i * int(65 * u); star(d, cx, sy, int((30 if i != 1 else 24) * u), c)
        if i < 2: d.ellipse([cx + int(28 * u), sy - int(4 * u), cx + int(36 * u), sy + int(4 * u)], fill=c)
    return half

def frame(W, H, title, name, col, name_col, tag_bg, tag_fg, star_cols, bar_cols):
    """点対称の額縁：半分を作り、180°回したコピーと重ねる（鏡文字にしない）"""
    a = _frame_half(W, H, title, name, col, name_col, tag_bg, tag_fg, star_cols, bar_cols[0])
    b = _frame_half(W, H, title, name, col, name_col, tag_bg, tag_fg, star_cols, bar_cols[1])
    out = b.rotate(180); out.alpha_composite(a); return out

def ground(W, H, cx, cy, top=132, fall=120, grid=100, grid_alpha=34):
    """対策1：中間の灰のグラデーション（中央が明るい）＋薄い格子（別レイヤーで重ねる）"""
    yy, xx = np.mgrid[0:H, 0:W]
    r = np.sqrt(((xx - cx) / W) ** 2 + ((yy - cy) / H) ** 2)
    L = top - fall * r ** 1.4
    g = np.clip(np.stack([L, L + 1, L + 4], -1), 20, 255)
    bg = Image.fromarray(g.astype(np.uint8)).convert("RGBA")
    gl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(gl)
    for x in range(0, W, grid): d.line([(x, 0), (x, H)], fill=(255, 255, 255, grid_alpha), width=2)
    for y in range(40, H, grid): d.line([(0, y), (W, y)], fill=(255, 255, 255, grid_alpha), width=2)
    bg.alpha_composite(gl); return bg

def _splat_mask(W, H, cx, cy, R, n, seed):
    rnd = random.Random(seed); m = Image.new("L", (W, H), 0); md = ImageDraw.Draw(m)
    for _ in range(n):
        a = rnd.uniform(0, 2 * math.pi); dist = R * rnd.random() ** 0.6
        s = max(3, R * 0.22 * rnd.random() ** 2.2)
        x, y = cx + math.cos(a) * dist, cy + math.sin(a) * dist * 0.8
        md.ellipse([x - s, y - s, x + s, y + s], fill=255)
        if rnd.random() < 0.18 and s > 8:   # 垂れ
            ln = rnd.uniform(30, 140); md.line([(x, y), (x + rnd.uniform(-6, 6), y + ln)], fill=255, width=int(s * 0.5))
            md.ellipse([x - s * 0.4, y + ln - s * 0.4, x + s * 0.4, y + ln + s * 0.4], fill=255)
    for _ in range(int(n * 0.6)):           # 遠くの細かい滴
        a = rnd.uniform(0, 2 * math.pi); dist = R * rnd.uniform(0.9, 1.8); s = rnd.uniform(2, 7)
        x, y = cx + math.cos(a) * dist, cy + math.sin(a) * dist * 0.8
        md.ellipse([x - s, y - s, x + s, y + s], fill=255)
    return m.filter(ImageFilter.GaussianBlur(5)).point(lambda v: 255 if v > 110 else 0)

def splat(c, col, x, y, r, n, seed):
    """対策1：垂れと色ムラのある塗料の飛び散り"""
    W, H = c.size; m = _splat_mask(W, H, x, y, r, n, seed)
    nz = Image.fromarray((np.random.rand(H // 40 + 1, W // 40 + 1) * 22 + 233).astype(np.uint8)).resize((W, H), Image.BICUBIC)
    nzf = np.asarray(nz, float) / 255
    rgb = np.stack([np.full((H, W), col[i], float) * nzf for i in range(3)], -1).astype(np.uint8)
    layer = Image.fromarray(rgb).convert("RGBA"); layer.putalpha(m); c.alpha_composite(layer)

def window(c, src, CX, CY, R, ax=0.5, ay=0.5):
    """対策3：描き込みのある絵を円形窓へ。暗部だけ網点、縁を暗く落とし、影を付ける"""
    ill = cover(Image.open(src).convert("RGBA"), 2 * R, 2 * R, ax, ay)
    dots = Image.new("L", ill.size, 0); hd = ImageDraw.Draw(dots)
    for y in range(0, 2 * R, 14):
        for x in range((y // 14) % 2 * 7, 2 * R, 14):
            hd.ellipse([x - 2, y - 2, x + 2, y + 2], fill=255)
    lum = ill.convert("L").point(lambda v: 0 if v > 150 else int((150 - v) * 0.6))
    dmask = Image.fromarray((np.asarray(dots, float) * np.asarray(lum, float) / 255).astype(np.uint8))
    ill = Image.composite(Image.new("RGBA", ill.size, (0, 0, 0, 255)), ill, dmask)
    edge = Image.new("L", ill.size, 0); ImageDraw.Draw(edge).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255)
    edge = edge.filter(ImageFilter.GaussianBlur(40)).point(lambda v: min(255, int(v * 1.6)))
    ill = Image.composite(ill, Image.new("RGBA", ill.size, (12, 11, 14, 255)), edge)
    cm = Image.new("L", ill.size, 0); ImageDraw.Draw(cm).ellipse([0, 0, 2 * R - 1, 2 * R - 1], fill=255); ill.putalpha(cm)
    W, H = c.size
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse([CX - R + 18, CY - R + 22, CX + R + 18, CY + R + 22], fill=(0, 0, 0, 120))
    c.alpha_composite(sh.filter(ImageFilter.GaussianBlur(18))); c.alpha_composite(ill, (CX - R, CY - R))

def dashed_ring(c, cx, cy, r, col=(240, 236, 235), width=4, step=5, on=2.6):
    d = ImageDraw.Draw(c)
    for i in range(int(360 / step)):
        a0 = i * step; d.arc([cx - r, cy - r, cx + r, cy + r], a0, a0 + on, fill=col, width=width)

def dashes(c, x, y, length, ang, alpha=170, w=3, seg=18, gap=16):
    d = ImageDraw.Draw(c); co, si = math.cos(ang), math.sin(ang); t = 0
    while t < length:
        d.line([(x + co * t, y + si * t), (x + co * (t + seg), y + si * (t + seg))], fill=(240, 236, 235, alpha), width=w); t += seg + gap

def box(c, x, y, txt, f, pad, bw, bg=GRAYBOX, fg=INK, shadow=True):
    """対策4：見出しは黒フチ・落ち影の文字にせず、黒枠の箱に入れる（影は箱にだけ付ける）"""
    t = text_layer(txt, f, fg)
    w, h = t.width + pad * 2, t.height + pad * 2
    d = ImageDraw.Draw(c)
    if shadow: d.rectangle([x + 10, y + 10, x + w + 10, y + h + 10], fill=INK)
    d.rectangle([x, y, x + w, y + h], fill=bg, outline=INK, width=bw)
    c.alpha_composite(t, (x + pad, y + pad)); return y + h

def band(c, x, y, w, h, angle, col, side_col, txt, f, fg, text_x=200):
    """厚みのある斜めの板（側面を下にずらして描く）。文字はフチなし"""
    b = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    bd.rectangle([0, 26, w, h + 26], fill=side_col)
    bd.rectangle([0, 0, w, h], fill=col, outline=INK, width=7)
    tl = text_layer(txt, f, fg); b.alpha_composite(tl, (text_x, (h - tl.height) // 2))
    c.alpha_composite(b.rotate(angle, expand=True, resample=Image.BICUBIC), (x, y))

def finish(c, sigma=6, blur=0.45, vignette=0.28):
    """対策1：全体のざらつき・わずかなぼけ・周辺減光"""
    W, H = c.size
    yy, xx = np.mgrid[0:H, 0:W]
    a = np.asarray(c.convert("RGB")).astype(float) + np.random.normal(0, sigma, (H, W, 1))
    vig = 1 - vignette * np.clip(np.sqrt(((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2) - 0.55, 0, 1) ** 1.2
    a *= vig[..., None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(blur))

# ---------------- 設定ファイルから合成 ----------------
def render(spec, base_dir):
    W, H = spec["size"]
    random.seed(spec.get("seed", 1)); np.random.seed(spec.get("seed", 1))
    g = spec.get("ground", {})
    c = ground(W, H, *g.get("center", [W // 2, H // 2]), top=g.get("top", 132), fall=g.get("fall", 120))
    for s in spec.get("splats", []):
        splat(c, hexrgb(s["color"]), s["x"], s["y"], s["r"], s.get("n", 50), s.get("seed", 1))
    w = spec.get("window")
    if w:
        img = os.path.join(base_dir, w["image"])
        if w.get("panel") and not os.path.exists(img):
            import panel  # 絵無し版：窓の中身を文字と図形だけで作る
            panel.render_panel(json.load(open(os.path.join(base_dir, w["panel"]), encoding="utf-8"))).save(img, quality=94)
            print("panel:", img)
        window(c, img, w["x"], w["y"], w["r"], w.get("ax", 0.5), w.get("ay", 0.5))
    for r in spec.get("rings", []):
        dashed_ring(c, r["x"], r["y"], r["r"])
    for dsh in spec.get("dashes", []):
        dashes(c, *dsh)
    bnd = spec.get("band")
    if bnd:
        band(c, bnd["x"], bnd["y"], bnd["w"], bnd["h"], bnd["angle"], hexrgb(bnd["color"]), hexrgb(bnd["side_color"]),
             bnd["text"], font(bnd.get("font", "dela"), bnd["size"]), hexrgb(bnd.get("fg", "#F7F4F2")), bnd.get("text_x", 200))
    y = None
    for b in spec.get("boxes", []):
        by = b["y"] if b.get("y") != "next" else y + b.get("gap", 26)
        y = box(c, b["x"], by, b["text"], font(b.get("font", "dela"), b["size"]), b.get("pad", 22), b.get("border", 8),
                hexrgb(b.get("bg", "#C9CACD")), hexrgb(b.get("fg", "#0B0A0C")), b.get("shadow", True))
    f = spec["frame"]
    c.alpha_composite(frame(W, H, f["title"], f["name"], hexrgb(f["color"]), hexrgb(f.get("name_color", f["color"])),
                            hexrgb(f["tag_bg"]), hexrgb(f["tag_fg"]), [hexrgb(x) for x in f["stars"]], [hexrgb(x) for x in f["bars"]]))
    fin = spec.get("finish", {})
    return finish(c, fin.get("noise", 6), fin.get("blur", 0.45), fin.get("vignette", 0.28))

if __name__ == "__main__":
    if len(sys.argv) < 2: raise SystemExit(__doc__)
    sp = sys.argv[1]; spec = json.load(open(sp, encoding="utf-8"))
    out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(os.path.dirname(os.path.abspath(sp)), spec.get("output", "out.png"))
    render(spec, os.path.dirname(os.path.abspath(sp))).save(out); print("saved:", out)
    print("check:", f"python {os.path.join(HERE, 'check.py')} --mode {spec.get('mode', 'genai')} {out}")
