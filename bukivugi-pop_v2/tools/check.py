"""ブキヴギポップ 安っぽさチェック v2（主役の作り方ごとの基準）

使い方:
    python check.py [--mode genai|drawn|noart] <画像> [<画像> ...]

960px幅に縮小して3つの指標を測り、主役の作り方（mode）ごとの基準と比べる。
mode を省くと genai（生成AIの絵）。設定ファイルの "mode" と同じ値を指定する。
基準は ../STYLE.md の「6. 安っぽく見えないための条件」。

合否を最終的に決めるのは人の講評。チェックは目安で、講評と食い違ったら基準のほうを見直す。
"""
import sys
import numpy as np
from PIL import Image, ImageFilter

LABELS = {
    "colors": "色の数（各チャンネル8段で丸めた種類数）",
    "edges":  "輪郭の量（エッジ検出で40超の画素の割合、%）",
    "dark":   "一番暗いところ（明るさの下位1%、0〜255）",
}
# 基準：(下限, 上限)。合格品はすべて通り、没（安っぽい）はすべて落ちることを確かめた値
#   合格 genai（examples 01〜04 ほか計5枚）：色数 1,089〜4,288、輪郭 13.7〜17.9%、暗部 0.3〜4.3
#   合格 drawn（examples 05）：色数 1,056、輪郭 8.8%、暗部 6.7
#   合格 noart（examples 06）：色数 811、輪郭 11.6%、暗部 6.0
#   没 5枚：色数 361〜1,000、輪郭 5.8〜13.0%、暗部 0〜14
TARGETS = {
    "genai": {"colors": (1000, None), "edges": (9.0, None), "dark": (None, 6.0)},
    "drawn": {"colors": (1000, None), "edges": (8.5, None), "dark": (None, 7.0)},
    "noart": {"colors": (700, None),  "edges": (9.0, None), "dark": (None, 6.0)},
}
MODE_NAMES = {"genai": "生成AIの絵", "drawn": "スクリプトで描いた絵", "noart": "絵無し（文字と図形だけ）"}

def measure(path):
    im = Image.open(path).convert("RGB")
    im = im.resize((960, max(1, int(960 * im.height / im.width))))
    a = np.asarray(im).astype(int)
    q = a // 8
    colors = len(np.unique(q[..., 0] * 1024 + q[..., 1] * 32 + q[..., 2]))
    e = np.asarray(im.convert("L").filter(ImageFilter.FIND_EDGES)).astype(float)
    edges = (e > 40).mean() * 100
    dark = float(np.percentile(a.mean(2), 1))
    return {"colors": colors, "edges": edges, "dark": dark}

def judge(m, mode="genai"):
    return {k: (lo is None or m[k] >= lo) and (hi is None or m[k] <= hi) for k, (lo, hi) in TARGETS[mode].items()}

if __name__ == "__main__":
    args = sys.argv[1:]
    mode = "genai"
    if args[:1] == ["--mode"]:
        mode = args[1]; args = args[2:]
    if mode not in TARGETS: raise SystemExit(f"mode は {', '.join(TARGETS)} のどれか")
    if not args: raise SystemExit(__doc__)
    allok = True
    print(f"mode: {mode}（{MODE_NAMES[mode]}）")
    for p in args:
        m = measure(p); r = judge(m, mode); allok &= all(r.values())
        print(f"== {p}")
        for k, (lo, hi) in TARGETS[mode].items():
            rng = (f">= {lo}" if lo is not None else "") + (f"<= {hi}" if hi is not None else "")
            print(f"  {'OK ' if r[k] else 'NG '} {LABELS[k]}: {m[k]:.1f}  （基準 {rng}）")
    print("総合:", "合格範囲" if allok else "基準外あり（STYLE.md の 6. を見直す）")
    sys.exit(0 if allok else 1)
