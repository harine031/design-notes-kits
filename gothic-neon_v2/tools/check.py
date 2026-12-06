"""ゴシックネオン（Gothic Neon）品質チェック

使い方:
    python check.py --mode neon|corridor <画像> [<画像> ...]

960px幅に縮小して6つの指標を測り、型（mode）ごとの基準と比べる。
  neon     : ネオン歌詞の型（明るい地＋縦書きのネオンの題。examples 01・03・05・07）
  corridor : 光の回廊の型（暗い回廊＋光るモチーフの粒＋欧文ロゴ。examples 02・04・06・08）
基準は ../STYLE.md の「7. 品質の基準」。全項目 OK なら合格範囲。終了コードは不合格があれば 1。

合否を最終的に決めるのは人の講評。チェックは目安で、講評と食い違ったら基準のほうを見直す。
"""
import sys
import numpy as np
from PIL import Image, ImageFilter

LABELS = {
    "lum":  "明るさの中央値（0〜255）",
    "dark": "暗い画素（明るさ40未満、%）",
    "sat":  "彩度の高い画素（彩度0.35超かつ明度0.25超、%）",
    "conc": "色相のまとまり（彩度の高い画素のうち、平均色相から±40°以内、%）",
    "glow": "光のにじみ（ぼかし12で150超、かつ白飛び235未満の画素、%）",
    "p99":  "一番明るいところ（明るさの上位1%、0〜255）",
}
# 基準：(下限, 上限)。合格8枚（examples の reference）はすべて通り、没（ゴシックの型の試作）は両方の型で落ちることを確かめた値
#   合格 neon 4枚    ：lum 79〜108 / dark 13.9〜21.0 / sat 66.0〜78.6 / conc 95.7〜97.8 / glow 13.5〜32.8 / p99 223〜232
#   合格 corridor 4枚：lum 33〜51 / dark 40.6〜56.3 / sat 53.2〜53.9 / conc 94.8〜97.5 / glow 6.6〜11.6 / p99 215〜243
#   没 1枚           ：lum 12 / dark 69.6 / sat 16.5 / conc 66.2 / glow 2.3 / p99 187
COMMON = {"sat": (45, None), "conc": (90, None), "p99": (205, None)}
TARGETS = {
    "neon":     dict(lum=(70, 135), dark=(None, 28), glow=(10, None), **COMMON),
    "corridor": dict(lum=(25, 60), dark=(35, 62), glow=(5, None), **COMMON),
}
MODE_NAMES = {"neon": "ネオン歌詞の型", "corridor": "光の回廊の型"}


def measure(path):
    im = Image.open(path).convert("RGB")
    im = im.resize((960, max(1, round(960 * im.height / im.width))), Image.BILINEAR)
    g = im.convert("L")
    L = np.asarray(g).astype(float)
    hsv = np.asarray(im.convert("HSV")).astype(float) / 255.0
    h, s, v = hsv[..., 0] * 2 * np.pi, hsv[..., 1], hsv[..., 2]
    sm = (s > 0.35) & (v > 0.25)
    if sm.any():
        mean = np.arctan2(np.sin(h[sm]).mean(), np.cos(h[sm]).mean())
        d = np.abs(np.angle(np.exp(1j * (h[sm] - mean))))
        conc = (d <= np.radians(40)).mean() * 100
    else:
        conc = 0.0
    b = np.asarray(g.filter(ImageFilter.GaussianBlur(12))).astype(float)
    return {
        "lum": float(np.median(L)),
        "dark": (L < 40).mean() * 100,
        "sat": sm.mean() * 100,
        "conc": conc,
        "glow": ((b > 150) & (L < 235)).mean() * 100,
        "p99": float(np.percentile(L, 99)),
    }


def judge(m, mode):
    return {k: (lo is None or m[k] >= lo) and (hi is None or m[k] <= hi) for k, (lo, hi) in TARGETS[mode].items()}


if __name__ == "__main__":
    args = sys.argv[1:]
    mode = None
    if args[:1] == ["--mode"]:
        mode = args[1] if len(args) > 1 else None; args = args[2:]
    if mode not in TARGETS or not args:
        raise SystemExit(__doc__)
    allok = True
    print(f"mode: {mode}（{MODE_NAMES[mode]}）")
    for p in args:
        m = measure(p); r = judge(m, mode); allok &= all(r.values())
        print(f"== {p}")
        for k, (lo, hi) in TARGETS[mode].items():
            rng = " ".join(x for x in ((f">= {lo}" if lo is not None else ""), (f"<= {hi}" if hi is not None else "")) if x)
            print(f"  {'OK ' if r[k] else 'NG '} {LABELS[k]}: {m[k]:.1f}  （基準 {rng}）")
        print("  => " + ("合格範囲" if all(r.values()) else "基準外"))
    sys.exit(0 if allok else 1)
