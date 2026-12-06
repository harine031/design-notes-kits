# 青の網点図形コラージュ（Blue Halftone Collage）配布パッケージ v1

静止画デザインのスタイル「青の網点図形コラージュ」を、このフォルダーだけで再現するためのパッケージ。サムネ・ポスター・SNS画像などに使う。

> 白地に水色・青・蛍光の黄緑の図形と網点を飛ばし、同じ人物を淡色・影絵・単色の影に作り替えて、斜めの細いゴシックを添える。

## 中身

| パス | 内容 |
|------|------|
| `STYLE.md` | スタイル仕様のすべて（配色・書体・構図・描き方・装飾・やること / やらないこと・品質の基準） |
| `PROMPTS.md` | 素材の絵の生成プロンプト（見本に使った全文と、新しい題材用の型） |
| `examples/` | 合格品5枚（`*_reference.png`）、それを組んだ `design.html`、素材（`art/` 生成した絵、`g/` 下ごしらえ済み）。**見本はこの5枚だけ** |
| `tools/prep.py` | 素材の下ごしらえ（`examples/art` → `examples/g`）。部品は `tools/imgtools.py` |
| `tools/render.py` | 書き出し。`design.html` の盤面をヘッドレスの Chrome / Edge で PNG にする。共通の CSS・JS は `tools/base.css`・`tools/base.js` |
| `tools/check.py` | 品質チェック。明るさ・暗さ・彩度・スタイルの色の近さの4指標を `tools/check.json` の基準と比べる |
| `fonts/` | 同梱フォントとライセンス、同梱していない書体の入手先 |
| `manifest.json` | パッケージ情報（スタイル名・版・ファイル一覧・SHA256） |
| `LICENSE` | CC BY 4.0（フォントは対象外） |

## 3ステップで使う

**作り始める前に、画像生成ができる環境かを確認し、今回画像生成を使うかどうかを利用者に質問する。** 使わない場合は、手持ちの絵や写真を `prep.py` で下ごしらえするか、文字と図形だけで組む。

```
pip install pillow numpy scipy
python tools/prep.py                                  # 1. 素材の下ごしらえ（examples/art → examples/g。見本と同じものができる）
python tools/render.py examples/design.html           # 2. 見本を書き出して動作確認（examples/out/ にできる）
python tools/check.py examples/out/*.png              # 3. 品質チェック（全項目 OK なら合格範囲）
```

- 新しい題材は `examples/design.html` の盤面を複製し、文言・大きさ・素材を替えて `render.py` で書き出す。
- AI に作らせるときは「`STYLE.md` と `examples/*_reference.png` を見本に、`design.html` に盤面を足して `tools/render.py` で書き出し、`tools/check.py` で確かめて」と頼めば足りる。
- 書き出しには Chrome・Edge・Chromium のどれかが要る（見つからないときは環境変数 `CHROME` にパスを入れる）。
- 同梱していない書体がある（`fonts/README.md`）。無い環境では別の書体で代わりに書き出され、見本と字形が変わる。

## 動作確認

- 2026-12-06：このパッケージだけを空のフォルダーへ写して確かめた（Windows 11、Python 3.10、Chrome）。
  - `tools/prep.py` で `examples/art` から作った `examples/g` の6ファイルが、同梱のものとバイト単位で同じ。
  - `tools/render.py` で書き出した5枚のうち5枚が `*_reference.png` とバイト単位で同じ。
  - `tools/check.py` は reference 5/5 枚と書き出し 5/5 枚を合格範囲にした。
- 没にした試作7枚のうち4枚を `check.py` が基準外にした。残りは基準の範囲内（没の多くは同じ盤面を別の組み方で作った版で、色と明るさは合格品と近い。見た目の判定は目で行う）。
- 見本にない題材を1枚作った：盤面 A を複製して文言だけ替えた「thumb_drum_yearend」（絵は見本と同じ）。`check.py` は合格範囲。見た目の確認はAIの目視だけで、講評は受けていない。

## 権利

- `examples/` の画像はこのスタイルの試作として作ったもの。絵の素材は手元の画像生成（ComfyUI）で作った。題名・文言・名前はすべて架空。
- このスタイルは既存の映像のデザイン分析から型と比率を抽出して作った。元作品の画像・題名・歌詞・ロゴ・人物は含めていないし、使わない。
- このパッケージは CC BY 4.0（`LICENSE`）。`fonts/` のフォントは対象外で、それぞれのライセンス（`fonts/README.md`）に従う。
