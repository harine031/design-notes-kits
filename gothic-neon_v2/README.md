# ゴシックネオン（Gothic Neon）配布パッケージ v2

静止画デザインのスタイル「ゴシックネオン」（旧名：紫蝶ゴシックネオン）の**光る型**を、このフォルダーだけで再現するためのパッケージ。サムネ・ポスター・SNS画像などに使う。

> 暗い紫の闇に、白い芯の光をにじませ、銅版画のモチーフ（蝶・百合・羽根など、1枚に1種類）を光らせる。光の色は紫・青・金・赤から選ぶ。

## 中身

| パス | 内容 |
|------|------|
| `STYLE.md` | スタイル仕様のすべて（2つの型・光の色・書体・光のレシピと重ねる順番・構図・品質の基準・やらないこと） |
| `PROMPTS.md` | 背景とモチーフの生成プロンプト（合格品に使った全文と、新しい題材用の型） |
| `examples/` | 合格品8枚（`*_reference.png`）とその設定（`*.json`）、素材（`assets/`）。2つの型 × 4色。**見本はこの8枚だけ**（モチーフはどれも蝶） |
| `samples/` | 蝶以外のモチーフ（百合）の作例2枚と設定。講評前なので見本ではない（`*_unreviewed.png`） |
| `tools/render.py` | 合成ツール。設定ファイル（JSON）から画像を作る |
| `tools/gn.py` | 合成の部品（ネオン・光の輪・色ずれ・粒・文字の点検など）とフォント探索 |
| `tools/check.py` | 品質チェック。明るさ・暗さ・彩度・色のまとまり・光のにじみ・白い芯の6指標を、型（`--mode neon / corridor`）ごとの基準と比べる |
| `fonts/` | 同梱フォント（Noto Serif JP・Montserrat）とライセンス、游明朝の扱い |
| `manifest.json` | パッケージ情報（スタイル名・版・ファイル一覧・SHA256） |

## 3ステップで使う

```
pip install pillow numpy
python tools/render.py examples/01_poster_neon_purple.json         # 1. 見本を再現して動作確認（examples/ に *_render.png ができる）
python tools/render.py my_design.json out.png                       # 2. 見本の json を複製して、文言・色・素材を替える
python tools/check.py --mode neon out.png                           # 3. 品質チェック（mode は設定の "layout" と同じ。全項目 OK なら合格範囲）
```

- 主役の線画は設定の `"motif"`（白地に黒の銅版画の画像）。蝶に限らず、百合・薔薇・羽根・月・鍵なども同じ作り方で使える（`PROMPTS.md`）。neon では `"motifs"` に置く位置・大きさ・角度を書く。v1 の `"butterfly"` / `"butterflies"` もそのまま読める。
- 光の色は設定の `"palette"` を `purple` / `cyan` / `gold` / `crimson` に替えるだけ。
- neon の見本01（紫）だけ `"bg_keep_source_color": true`（背景の元の色を少し残す）。ほかの色では `false`。
- AI に作らせるときは「`STYLE.md` と `examples/*_reference.png` を見本に、`tools/render.py` 用の設定ファイルを書いて合成して」と頼めば足りる。新しい背景は `PROMPTS.md` の型で生成する。

## v1 からの変更（v2、2026-12-05）

- マスターの指定「ゴシックネオンに、蝶にかぎらないようにして」で、スタイル名を「ゴシックネオン」に改め、主役の線画を蝶に限らない「モチーフ」にした。
- `render.py`：設定名 `butterfly` → `motif`、`butterflies` → `motifs`（v1 の名前も読む）。合成の中身は同じ。
- `samples/` に百合のモチーフの作例2枚を追加。素材 `examples/assets/lily_engraving.jpg` を追加。

## 動作確認

- v2（2026-12-05）：空のフォルダーで `examples/` の8つの設定から合成し、8枚とも合格品とバイト単位で同じになった。v1 の設定ファイルを v2 の `render.py` で合成しても同じ画像になった。`samples/` の百合の2枚は `check.py` の基準を通った（見た目はAIの目視だけ、講評前）。
- v1（2026-12-05）：このパッケージだけを空のフォルダーへ写し、`examples/` の8つの設定から合成した。8枚とも合格品とバイト単位で同じになった（Windows、游明朝あり）。
- `tools/check.py` は合格品8枚をそれぞれの型の基準ですべて合格にし、没にした試作（ゴシックの型、このパッケージには入れていない）を両方の型で不合格にした。neon の合格品は corridor の基準では不合格になる（型の取り違えも分かる）。
- 新しい題材を型ごとに1枚作り、チェックを通ることを確かめた：neon は青で「夜明けの翅」（LIVE TOUR）、corridor は赤で「MOONLIT ARCHIVE 月光の書架」。見本の json の文言と `palette` だけを替えた（背景の素材は見本と同じ）。見た目の確認はAIの目視だけで、講評は受けていない。
- 確認環境：Windows 11、Python 3、Pillow、numpy。macOS / Linux はフォント探索のみ対応していて、動かしてはいない。游明朝が無い環境では Noto Serif JP で代わりに作る（見本と字形が変わる）。

## 権利

- `examples/` の画像はこのスタイルの試作として作ったもの。背景とモチーフ（蝶・百合）の素材は画像生成AI（Gemini）で生成した。題名・文言・名前はすべて架空。
- このスタイルは既存のMV映像のデザイン分析から型と比率を抽出して作った。元作品の画像・題名・歌詞・ロゴ・人物は含めていないし、使わない。
- 同梱フォントのライセンスは `fonts/` を参照。
