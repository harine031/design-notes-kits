# 主役の絵の作り方（画像生成プロンプト）

主役の絵だけを生成する。**額縁・文字・テロップ・配色の仕上げは生成させず、`tools/bvp.py` で合成する。**

見本の主役の絵は、どれも次の型で作った（モデル：Gemini 画像生成、1K）。合格した4枚（見本01〜04）の実プロンプトは下に全文を載せた。画像生成を使わない作り方（見本05・06）は最後に書いた。

## 型（{ } を差し替える）

```
Flat 2D anime-style cel-shaded illustration, NO people, NO characters, NO animals, NO text, NO letters, NO logos.
{題材：何がどう置かれているか。物を5〜8個、重ねて密に}
Very thick pure-black ink outlines of uniform weight, hard-edged two-step cel shading with no soft gradients,
halftone dot texture in the shadows.
Color palette strictly limited: neutral grays, near-black, off-white, plus ONE accent color of {テーマ色の名前} ({#HEX})
used only on a few items.
Dense detail, objects overlapping each other and cropped by the image edges, dramatic perspective.
Background: dark charcoal gray with subtle halftone dots. Gritty printed-poster feel with slight grain.
```

要点
- **人物なし・文字なし・ロゴなし**を必ず書く（文字は合成で入れる）。
- 物を密に重ね、端で切れる構図にする（描き込みの量＝輪郭の量が安っぽさを防ぐ）。
- テーマ色は1色だけ、少数の物にだけ。3色テーマは3つの主役に1色ずつ。
- 円形窓に切り抜くので、主役は画面の中央寄りに置く。出力の縦横比は何でもよい（窓に合わせて切り出す）。
- 実在の製品に似すぎたら作り直す（ゲーム機・缶のロゴなど）。

## 見本01：配信サムネ（レトロゲーム）

```
Flat 2D anime-style cel-shaded illustration, NO people, NO characters, NO animals, NO text, NO letters, NO logos. A messy pile of retro video game hardware seen slightly from above at a dynamic tilted angle: a boxy CRT television with a glowing screen, several chunky game controllers with tangled coiled cables, stacked game cartridges, a handheld console, an energy drink can, scattered snacks wrappers. Very thick pure-black ink outlines of uniform weight, hard-edged two-step cel shading with no soft gradients, slight halftone dot texture in the shadows. Color palette strictly limited: neutral grays, near-black, off-white, plus ONE accent color of warm saturated orange (#F5821F) used only on a few items. Dense detail, objects overlapping each other and cropped by the image edges, dramatic perspective. Background: dark charcoal gray room with subtle halftone dots. Gritty printed-poster feel with slight grain.
```

## 見本02：告知ポスター（古着フリマ）

```
Flat 2D anime-style cel-shaded illustration, NO people, NO characters, NO mannequins, NO animals, NO text, NO letters, NO logos, NO brand marks. A crowded secondhand clothing flea market stall seen from a slightly high dynamic tilted angle: a metal clothing rack packed with hanging vintage jackets, denim, knit sweaters and shirts on hangers, a cardboard box overflowing with folded clothes, a pair of worn sneakers, a canvas tote bag, a bucket hat, hanging price tags left blank. Very thick pure-black ink outlines of uniform weight, hard-edged two-step cel shading with no soft gradients, halftone dot texture in the shadows. Color palette strictly limited: neutral grays, near-black, off-white cream, plus ONE accent color of deep violet (#7A3BE8) used only on a few garments. Dense detail, objects overlapping and cropped by the edges. Background: dark charcoal gray with subtle halftone dots. Gritty printed-poster feel with slight grain.
```

## 見本03：SNS商品告知（3色テーマ・ソーダ缶）

```
Flat 2D anime-style cel-shaded illustration, NO people, NO characters, NO animals, NO text, NO letters, NO logos, NO labels with writing. Three tall generic soda cans standing side by side at a low dramatic angle, each splashing with fizzy liquid, ice cubes and bubbles flying around them, a few citrus slices and berries. The cans have simple abstract geometric stripe patterns only. Can colors: one lime green (#9BD21E), one cyan blue (#1FA8E8), one hot pink (#F0408A); everything else is neutral grays, near-black and off-white. Very thick pure-black ink outlines of uniform weight, hard-edged two-step cel shading with no soft gradients, small white glossy highlights, halftone dot texture in the shadows. Dense detail, splashes overlapping the cans and cropped by the edges. Background: dark charcoal gray with subtle halftone dots. Gritty printed-poster feel with slight grain.
```

## 見本04：SNS縦長告知（屋台ラーメン）

```
Flat 2D anime-style cel-shaded illustration, NO people, NO characters, NO animals, NO text, NO letters, NO logos. A late-night ramen street stall counter seen slightly from above at a dynamic tilted angle: a big steaming bowl of ramen with chashu slices, a soft-boiled egg, nori and green onions, chopsticks lifting a tangle of noodles, a plate of gyoza, a blank paper lantern without any writing, a tall glass of beer, condiment jars, a stack of bowls, steam curling upward. Very thick pure-black ink outlines of uniform weight, hard-edged two-step cel shading with no soft gradients, halftone dot texture in the shadows. Color palette strictly limited: neutral grays, near-black, off-white, plus ONE accent color of deep crimson red (#C8202E) used only on a few items. Dense detail, objects overlapping each other and cropped by the image edges, dramatic perspective. Background: dark charcoal gray with subtle halftone dots. Gritty printed-poster feel with slight grain.
```

## 生成を使わないとき（見本05・06）

画像生成を使えない・使わないときは、主役を次のどちらかで作る。プロンプトは不要。

- **スクリプトで描く（mode: drawn）**：`examples/05_draw_vinyl.py` が書き方の例（レコード盤・ジャケット・木箱を Pillow+numpy で描く）。形のはっきりした物が向く。単体はフラットに見えるので、必ず窓に入れて額縁・網点と合わせる。
- **絵無し（mode: noart）**：`examples/06_panel.json` を複製して文字と色を変え、`tools/panel.py` で作る（`bvp.py` の設定に `window.panel` を書けば自動で作る）。値段や告知が主役の題材に向く。

## 他のモデルで使うとき

- Midjourney：末尾に `--no text, letters, logo, gradient, realistic, people` を付ける。
- Stable Diffusion 系：`NO ...` の部分を負のプロンプト欄へ移す。
- 生成した絵の色がずれても、テーマ色以外の色が少なければ使える。合成後に `tools/check.py` で確かめる。
