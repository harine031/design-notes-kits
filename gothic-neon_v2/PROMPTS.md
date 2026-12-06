# 素材の生成プロンプト

素材は**単体で、色を付けずに**作る。光の色・にじみ・文字はすべて `tools/render.py` が合成で付ける。人物・文字は入れない。

`examples/assets/` の3つは、下の「実プロンプト」で画像生成AI（Gemini）に作らせたもの。

## 実プロンプト（合格品に使った全文）

### 聖堂のステンドグラス（neon の背景）→ `examples/assets/stained_glass.jpg`

```
Gothic cathedral stained glass windows glowing in violet, magenta and amber light inside a dark chapel at night, soft bloom and light haze, slightly out of focus, dreamy, no people, no text
```

### 紫の回廊（corridor の背景）→ `examples/assets/violet_corridor.jpg`

```
Symmetrical dark corridor of tall stone pillars bathed in deep violet light, a tall glowing white-lavender arched doorway at the far center, dozens of small glowing white butterflies drifting toward the viewer, soft bloom, film grain, no people, no text
```

### 銅版画のモチーフ：蝶（見本で使ったもの。neon の主役、corridor の光る粒の形）→ `examples/assets/butterfly_engraving.jpg`

```
Antique copperplate engraving of a single swallowtail butterfly seen from directly above, wings fully spread, fine stippling and hatching, black ink on plain pure white paper, isolated, centered, no background, no text, no frame
```

## 型（新しい題材を作るとき）

`{ }` を入れ替える。光の色は背景の色に合わせなくてよい（`palette` が染め直す）が、近い色で作ると自然になる。

### neon の背景

```
{場所：Gothic cathedral / old theater / glass greenhouse / ...} {光るもの：stained glass windows / chandeliers / ...} glowing in {色：violet and magenta} light inside a dark {空間} at night, soft bloom and light haze, slightly out of focus, dreamy, no people, no text
```

- 明るい光の面が画面の半分以上ある絵を選ぶ（暗すぎると neon の基準の明るさに届かない）。
- ピントは甘く。くっきりした絵はぼかしても情報が多すぎる。

### corridor の背景

```
Symmetrical dark {回廊：corridor of tall stone pillars / cloister / library aisle} bathed in deep {色：violet} light, a tall glowing {扉の色：white-lavender} arched doorway at the far center, {舞うもの：dozens of small glowing white butterflies / petals / feathers / embers} drifting toward the viewer, soft bloom, film grain, no people, no text
```

- **左右対称・奥の扉が画面の中心**が条件。ロゴを扉の前に置くため。

### モチーフを替えるとき（蝶に限らない）

```
Antique copperplate engraving of a single {モチーフ：swallowtail butterfly / moth / lily / rose / feather / crescent moon / antique key / hourglass} seen from directly above, fine stippling and hatching, black ink on plain pure white paper, isolated, centered, no background, no text, no frame
```

- 百合の作例（`samples/`）の素材 `examples/assets/lily_engraving.jpg`：`Vintage botanical engraving of a stem of lilies with leaves and buds, stippled black ink on plain pure white paper, isolated, no background, no text, no frame`
- 白地に黒の線画で作る。`render.py` は明るさを反転して光の色で染めるので、白地が透明になる。

## 使わないもの

- 光の玉・飛び散りを図形で描くこと（安っぽく見えた）。光る粒は選んだモチーフの形から作る。
- 人物・キャラクター・実在のロゴの入った生成画像。
