# ティールコミック（Teal Comic）配布パッケージ v1

静止画デザインのスタイル「ティールコミック」を、このフォルダーだけで再現するためのパッケージ。サムネ・ポスター・SNS画像などに使う。

> くすんだティールの地に、レンガ赤と生成りの3色で「叫び」を描く。題名の英字を背景いっぱいに敷き、ギザギザの吹き出しと赤い拡声器（トゥーン調3D）が声の代わりになる。

## 中身

| パス | 内容 |
|------|------|
| `STYLE.md` | スタイル仕様のすべて（配色・書体・構図・描き方・装飾・やること / やらないこと・品質の基準） |
| `PROMPTS.md` | 素材の絵の生成プロンプト（見本に使った全文と、新しい題材用の型） |
| `examples/` | 合格品5枚（`*_reference.png`）、素材（`art/` 生成した絵）。**見本はこの5枚だけ** |
| `tools/make.py`・`tools/make_fix.py`・`tools/make_umbrella.py` | 見本の盤面を描く（Python・Pillow。1枚1関数、乱数は固定）。部品は `tools/tcp.py` |
| `tools/check.py` | 品質チェック。明るさ・暗さ・彩度・スタイルの色の近さの4指標を `tools/check.json` の基準と比べる |
| `fonts/` | 同梱フォントとライセンス、同梱していない書体の入手先 |
| `manifest.json` | パッケージ情報（スタイル名・版・ファイル一覧・SHA256） |
| `LICENSE` | CC BY 4.0（フォントは対象外） |

## 3ステップで使う

**作り始める前に、画像生成ができる環境かを確認し、今回画像生成を使うかどうかを利用者に質問する。** 使わない場合は、手持ちの絵や写真を `examples/art/` に置いて使うか、文字と図形だけで組む。

```
pip install pillow numpy
python tools/make.py                                  # 1. 見本を書き出して動作確認（examples/out/ にできる）
python tools/make_fix.py                              # 1. 見本を書き出して動作確認（examples/out/ にできる）
python tools/make_umbrella.py                         # 1. 見本を書き出して動作確認（examples/out/ にできる）
python tools/check.py examples/out/*.png              # 2. 品質チェック（全項目 OK なら合格範囲）
```

- 新しい題材は、近い見本の関数（`tools/make.py`・`tools/make_fix.py`・`tools/make_umbrella.py`）を複製して、文言・大きさ・配置・素材・乱数の種を替え、`examples/out/` へ書き出す。
- AI に作らせるときは「`STYLE.md` と `examples/*_reference.png` を見本に、`tools/` の見本の関数を複製して新しい盤面を描き、`tools/check.py` で確かめて」と頼めば足りる。

## 動作確認

- 2026-12-06：このパッケージだけを空のフォルダーへ写して確かめた（Windows 11、Python 3.10）。
  - `tools/make.py`・`tools/make_fix.py`・`tools/make_umbrella.py` で書き出した5枚のうち5枚が `*_reference.png` とバイト単位で同じ。
  - `tools/check.py` は reference 5/5 枚と書き出し 5/5 枚を合格範囲にした。
- 没にした試作1枚のうち0枚を `check.py` が基準外にした。残りは基準の範囲内（没の多くは同じ盤面を別の組み方で作った版で、色と明るさは合格品と近い。見た目の判定は目で行う）。
- 見本にない題材を1枚作った：`tools/make_umbrella.py` の盤面 D の文言を替えた「D_sns_still_waiting」（絵は見本と同じ）。`check.py` は合格範囲。見た目の確認はAIの目視だけで、講評は受けていない。

## 権利

- `examples/` の画像はこのスタイルの試作として作ったもの。絵の素材は手元の画像生成（ComfyUI）で作った。題名・文言・名前はすべて架空。
- このスタイルは既存の映像のデザイン分析から型と比率を抽出して作った。元作品の画像・題名・歌詞・ロゴ・人物は含めていないし、使わない。
- このパッケージは CC BY 4.0（`LICENSE`）。`fonts/` のフォントは対象外で、それぞれのライセンス（`fonts/README.md`）に従う。
