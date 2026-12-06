"""表紙の型 examples/cover.html に盤面の値（examples/boards.json）を入れて、ヘッドレスの Chrome で PNG にする。

使い方:
  python tools/render.py                 # 全部の盤面 → examples/out/<name>.png
  python tools/render.py a c             # 盤面 a と c だけ
  python tools/render.py --boards my_boards.json --out out2

- 盤面 k は examples/g/{k}_bg.jpg（背景）と examples/g/{k}_obj.png（盗品）を使う（tools/key.py → tools/grade.py で作る）。
- 使うブラウザーは Chrome → Edge → Chromium の順に探す。決めたいときは環境変数 CHROME にパスを入れる。
- HTML・素材・fonts/ を一時フォルダーへ写してから書き出す（クラウドのフォルダー上だと、大きな画像の読み込み待ちで止まることがあるため）。
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import uuid
from pathlib import Path

from PIL import Image

KIT = Path(__file__).resolve().parents[1]
EX = KIT / 'examples'
CANDIDATES = [
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
]
NAMES = ['google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'microsoft-edge', 'chrome', 'msedge']


def browser():
    if os.environ.get('CHROME'):
        return os.environ['CHROME']
    for c in CANDIDATES:
        if Path(c).exists():
            return c
    for n in NAMES:
        p = shutil.which(n)
        if p:
            return p
    sys.exit('Chrome / Edge / Chromium が見つからない。環境変数 CHROME にブラウザーのパスを入れて実行し直して。')


def main():
    args = sys.argv[1:]
    opts = {}
    for flag in ('--boards', '--out'):
        if flag in args:
            i = args.index(flag)
            opts[flag] = Path(args[i + 1]).resolve()
            del args[i:i + 2]
    boards = json.loads((opts.get('--boards') or EX / 'boards.json').read_text(encoding='utf-8'))
    out_dir = opts.get('--out') or EX / 'out'
    out_dir.mkdir(parents=True, exist_ok=True)
    keys = args or list(boards)
    exe = browser()
    tpl = (EX / 'cover.html').read_text(encoding='utf-8')
    work = Path(tempfile.mkdtemp(prefix='mystyle_cover_'))
    try:
        (work / 'examples' / 'g').mkdir(parents=True)
        (work / 'fonts').mkdir()
        for f in (KIT / 'fonts').iterdir():
            if f.suffix.lower() in ('.ttf', '.otf', '.ttc', '.woff2'):
                shutil.copyfile(f, work / 'fonts' / f.name)
        for k in keys:
            o = boards[k]
            W, H = o['size']
            shutil.copyfile(EX / 'g' / f'{k}_bg.jpg', work / 'examples' / 'g' / f'{k}_bg.jpg')
            # 盗品は表示幅の1.4倍まで縮めて渡す（大きな PNG の読み込み待ちで止まらないように）
            im = Image.open(EX / 'g' / f'{k}_obj.png')
            tw = min(im.width, round(o['obj']['w'] * 1.4))
            im.resize((tw, round(im.height * tw / im.width)), Image.LANCZOS).save(work / 'examples' / 'g' / f'{k}_obj.png', compress_level=1)
            tmp = work / 'examples' / f'_r_{k}_{uuid.uuid4().hex[:6]}.html'
            tmp.write_text(tpl.replace('/*DATA*/{}', json.dumps({'k': k, 'board': o, 'ratio': im.height / im.width}, ensure_ascii=False)), encoding='utf-8')
            out = out_dir / f"{o['name']}.png"
            if out.exists():
                out.unlink()
            with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
                subprocess.run([exe, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                                '--allow-file-access-from-files', f'--user-data-dir={prof}', f'--window-size={W},{H}',
                                '--virtual-time-budget=15000', f'--screenshot={out}', tmp.as_uri()], capture_output=True, timeout=240)
            if not out.exists() or Image.open(out).size != (W, H):
                raise SystemExit(f'書き出しに失敗：{k}（{o["name"]}）')
            print(out)
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == '__main__':
    main()
