"""品質チェック（mystyle-dist/1 の共通）。基準は同じフォルダーの check.json。

使い方:
  python tools/check.py out.png [out2.png ...]
  python tools/check.py --json out.png        # 数値を JSON で出す

長辺 960px に縮めて4つの指標を測り、check.json の範囲と比べる。全項目 OK なら合格範囲。
- luma_median：明るさの中央値（0〜255）
- dark_pct：暗い画素（明るさ 40 未満）の割合 %
- sat_pct：彩度の高い画素（彩度 0.4 以上かつ明るさ 0.25 以上）の割合 %
- palette_pct：スタイルの色（check.json の palette）に近い画素（RGB の距離 48 以内）の割合 %
基準は合格品の値に余裕を足して決めた。数値が範囲内でも、見た目の確認（STYLE.md のやること / やらないこと）は別に行う。
"""
import glob
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent


def hx(c):
    return np.array([int(c[i:i + 2], 16) for i in (1, 3, 5)], np.float32)


def measure(path, palette):
    im = Image.open(path).convert('RGB')
    s = 960 / max(im.size)
    if s < 1:
        im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32)
    L = a @ np.array([.299, .587, .114], np.float32)
    mx, mn = a.max(2), a.min(2)
    sat = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1), 0)
    pal = np.stack([hx(c) for c in palette])
    flat = a.reshape(-1, 3)
    d = np.full(len(flat), np.inf, np.float32)
    for c in pal:
        d = np.minimum(d, np.sqrt(((flat - c) ** 2).sum(1)))
    return {
        'luma_median': round(float(np.median(L)), 1),
        'dark_pct': round(float((L < 40).mean() * 100), 1),
        'sat_pct': round(float(((sat >= .4) & (mx >= 64)).mean() * 100), 1),
        'palette_pct': round(float((d <= 48).mean() * 100), 1),
    }


def judge(m, ranges):
    return {k: ranges[k][0] <= m[k] <= ranges[k][1] for k in ranges}


def main():
    args = sys.argv[1:]
    as_json = '--json' in args
    files = []
    for a in args:
        if a == '--json':
            continue
        hits = sorted(glob.glob(a)) if any(ch in a for ch in '*?[') else [a]
        files += [h for h in hits if not h.endswith('_sheet.jpg')]
    if not files:
        sys.exit(__doc__)
    cfg = json.loads((HERE / 'check.json').read_text(encoding='utf-8'))
    result = {}
    bad = 0
    for f in files:
        m = measure(f, cfg['palette'])
        ok = judge(m, cfg['ranges'])
        result[f] = {'metrics': m, 'ok': ok, 'pass': all(ok.values())}
        bad += not all(ok.values())
        if not as_json:
            print(f'{Path(f).name}: {"合格範囲" if all(ok.values()) else "基準外"}')
            for k, v in m.items():
                lo, hi = cfg['ranges'][k]
                print(f'  {"OK" if ok[k] else "NG"} {k} = {v}（基準 {lo}〜{hi}）')
    if as_json:
        print(json.dumps(result, ensure_ascii=False, indent=1))
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    main()
