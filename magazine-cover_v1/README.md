# マガジンカバー（Magazine Cover）配布パッケージ v1

静止画デザインのスタイル「マガジンカバー」を、このフォルダーだけで再現するためのパッケージ。雑誌表紙・ポスター・SNS画像・サムネなどに使う。

> 荒らされた現場を一つの色相で描き、盗まれた品も同じ色調に染めて特大の欧文の題の前に大きく置き、細い見出し行と小さな紙もので誌面にする。

## 中身

| パス | 内容 |
|------|------|
| `STYLE.md` | スタイル仕様のすべて（配色・書体・構図・色の仕上げ・やること / やらないこと・品質の基準） |
| `PROMPTS.md` | 素材の絵の生成プロンプト（見本に使った全文と、新しい題材用の型） |
| `examples/` | 合格品5枚（`*_reference.png`）、表紙の型 `cover.html` と盤面の値 `boards.json`、素材（`art/` 生成した絵、`cut/` 切り抜き、`g/` 色の仕上げ済み）。**見本はこの5枚だけ** |
| `tools/key.py` | 盗品の切り抜き（`examples/art/thief_*_obj.jpg` → `examples/cut/`） |
| `tools/grade.py` | 色の仕上げ（背景と盗品を回の色調へ。→ `examples/g/`） |
| `tools/render.py` | 書き出し。`cover.html` に `boards.json` の盤面を入れて、ヘッドレスの Chrome / Edge で PNG にする |
| `tools/check.py` | 品質チェック。明るさ・暗さ・彩度・スタイルの色の近さの4指標を `tools/check.json` の基準と比べる |
| `fonts/` | 同梱フォントとライセンス、同梱していない書体の入手先 |
| `manifest.json` | パッケージ情報（スタイル名・版・ファイル一覧・SHA256） |
| `LICENSE` | CC BY 4.0（フォントは対象外） |

## 3ステップで使う

**作り始める前に、画像生成ができる環境かを確認し、今回画像生成を使うかどうかを利用者に質問する。** 使わない場合は、手持ちの絵（背景と、単色の地で撮った品か透過 PNG）で作る。

```
pip install pillow numpy scipy
python tools/key.py                                   # 1. 盗品の切り抜き（examples/art → examples/cut）
python tools/grade.py                                 # 1b. 色の仕上げ（→ examples/g。見本と同じものができる）
python tools/render.py                                # 2. 見本を書き出して動作確認（examples/out/ にできる）
python tools/check.py examples/out/*.png              # 3. 品質チェック（全項目 OK なら合格範囲）
```

- 新しい題材は `examples/boards.json` の盤面を複製し、色調・題・文言・盗品の位置を替えて `python tools/render.py キー` で書き出す（手順は `STYLE.md` の「作り方」）。
- AI に作らせるときは「`STYLE.md` と `examples/*_reference.png` を見本に、`boards.json` に盤面を足して `tools/key.py`・`tools/grade.py`・`tools/render.py` で書き出し、`tools/check.py` で確かめて」と頼めば足りる。
- 書き出しには Chrome・Edge・Chromium のどれかが要る（見つからないときは環境変数 `CHROME` にパスを入れる）。
- 同梱していない書体がある（`fonts/README.md`）。無い環境では別の書体で代わりに書き出され、見本と字形が変わる。

## 動作確認

- 2026-12-06：このパッケージだけを空のフォルダーへ写して確かめた（Windows 11、Python 3.10、Chrome）。
  - `examples/cut` と `examples/g` の15ファイルを消して `tools/key.py` → `tools/grade.py` で作り直し、同梱のものとバイト単位で同じ。
  - `tools/render.py` で書き出した5枚のうち5枚が `*_reference.png` とバイト単位で同じ（3回確かめ、1回目だけ C の題の字がわずかに違った（違う画素 4.4%）。2回目・3回目は5枚とも同じ。書体の読み込みの揺れと見ている）。
  - `tools/check.py` は reference 5/5 枚と書き出し 5/5 枚を合格範囲にした。
- 没にした試作10枚のうち1枚を `check.py` が基準外にした。残りは基準の範囲内（没の多くは同じ盤面を別の組み方で作った版で、色と明るさは合格品と近い。見た目の判定は目で行う）。
- 見本にない題材を1枚作った：盤面 e の絵（香水の回の背景と盗品）を使い、色調を天文の回の紺と金へ替え、題・文言を替えた「thumbnail-gift-shop」（`boards.json` に盤面を足して key → grade → render）。`check.py` は合格範囲。見た目の確認はAIの目視だけで、講評は受けていない。

## 権利

- `examples/` の画像はこのスタイルの試作として作ったもの。絵の素材は Google Gemini の画像生成で作った。題名・文言・店名はすべて架空。
- このスタイルは既存の画像のデザイン分析から型と比率を抽出して作った。参考にした画像・題名・人物は含めていないし、生成の参照にも使っていない。
- このパッケージは CC BY 4.0（`LICENSE`）。`fonts/` のフォントは対象外で、それぞれのライセンス（`fonts/README.md`）に従う。
