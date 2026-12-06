"""見本の HTML から画像を書き出す（mystyle-dist/1 の HTML 型のパッケージ共通）。

使い方:
  python tools/render.py examples/design.html            # 全部の盤面
  python tools/render.py examples/design.html A C        # 盤面 A と C だけ
  python tools/render.py my_design.html --out out        # 書き出し先を指定（既定は HTML と同じ場所の out/）

- HTML の <section class="bd" data-b="A" data-w="1920" data-h="1080" data-name="thumb">（class は無くてもよい）を1枚ずつ、
  ヘッドレスの Chrome（なければ Edge・Chromium）で data-w × data-h の PNG にする。出力は <キー>_<名前>.png。
- 使うブラウザーを決めたいときは環境変数 CHROME にそのパスを入れる。
- HTML・使う画像・tools/ の CSS と JS・fonts/ を一時フォルダーへ写してから書き出す
  （クラウドのフォルダー上だと、大きな画像の読み込み待ちで止まることがあるため）。
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from PIL import Image

KIT = Path(__file__).resolve().parents[1]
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
REF = re.compile(r'''(?:src=|href=|url\(|["'`])["']?((?:g|art|assets)/[^"'`)\s]+)''')
BOARD = re.compile(r'<section (?:class="bd" )?data-b="(\w+)" data-w="(\d+)" data-h="(\d+)" data-name="([\w-]+)"')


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


def stage(html_path):
    """KIT と同じ並び（examples/・tools/・fonts/）で一時フォルダーへ写す。"""
    work = Path(tempfile.mkdtemp(prefix='mystyle_render_'))
    rel = html_path.relative_to(KIT) if KIT in html_path.parents else Path('examples') / html_path.name
    dst = work / rel
    dst.parent.mkdir(parents=True, exist_ok=True)
    html = html_path.read_text(encoding='utf-8')
    dst.write_text(html, encoding='utf-8')
    for r in set(REF.findall(html)):
        (dst.parent / r).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(html_path.parent / r, dst.parent / r)
    for sub, pats in (('tools', ('*.css', '*.js')), ('fonts', ('*.ttf', '*.otf', '*.ttc', '*.woff2'))):
        (work / sub).mkdir(exist_ok=True)
        for pat in pats:
            for f in (KIT / sub).glob(pat):
                shutil.copyfile(f, work / sub / f.name)
    return work, dst, html


def main():
    args = sys.argv[1:]
    out = None
    if '--out' in args:
        i = args.index('--out')
        out = Path(args[i + 1]).resolve()
        del args[i:i + 2]
    if not args:
        sys.exit(__doc__)
    html_path = Path(args[0]).resolve()
    want = args[1:]
    out = out or html_path.parent / 'out'
    out.mkdir(parents=True, exist_ok=True)
    exe = browser()
    work, dst, html = stage(html_path)
    boards = [b for b in BOARD.findall(html) if not want or b[0] in want]
    if not boards:
        sys.exit('書き出す盤面が無い（<section data-b=... data-w=... data-h=... data-name=...> を確かめて）')

    def shot(b):
        key, w, h, name = b
        f = out / f'{key}_{name}.png'
        if f.exists():
            f.unlink()
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
            subprocess.run([exe, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=1',
                            '--allow-file-access-from-files', f'--user-data-dir={prof}', f'--window-size={w},{h}',
                            '--virtual-time-budget=15000', f'--screenshot={f}', dst.as_uri() + f'?b={key}'],
                           capture_output=True, timeout=240)
        if not f.exists() or Image.open(f).size != (int(w), int(h)):
            raise SystemExit(f'書き出しに失敗：{key}_{name}')
        return f

    try:
        with ThreadPoolExecutor(3) as ex:
            for f in ex.map(shot, boards):
                print(f)
    finally:
        shutil.rmtree(work, ignore_errors=True)


if __name__ == '__main__':
    main()
