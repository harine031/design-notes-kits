# 素材の生成プロンプト

素材の絵は単体で作り、色・文字・配置は `tools/prep.py` と `examples/design.html` で付ける。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- 手元の画像生成（ComfyUI）。モデルは Illustrious 系のアニメ調のもの（作者の手元のモデル。同系統のモデルで代えられる）。
- KSampler：steps 28、cfg 5.5、sampler euler_ancestral、scheduler normal。
- すべてのプロンプトの先頭に付けた品質語：`masterpiece, best quality, general, safe,`
- 否定語：`nsfw, explicit, nude, cleavage, underwear, text, watermark, signature, logo, username, speech bubble, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, jpeg artifacts`（素材ごとの追加は下に書く）

## 見本に使った実プロンプト

### `examples/art/a1.png`（704×1344、seed 2401）

```
1girl, solo, full body, standing, from side, profile facing right, long single braid, green hair ribbon, navy school coat, red scarf, plaid skirt, black tights, brown loafers, original character, anime screencap, flat color, cel shading, clean lineart, (pure white background:1.4), isolated
```

- 追加の否定語：`text, logo, shadow on wall, wall, scenery, floor, gray background, gradient background, multiple girls, cropped head, weapon`

### `examples/art/a2.png`（704×1344、seed 2402）

```
1boy, solo, full body, standing, from side, profile facing left, short messy hair, beige duffle coat, dark trousers, leather bag, sneakers, original character, anime screencap, flat color, cel shading, clean lineart, (pure white background:1.4), isolated
```

- 追加の否定語：`text, logo, shadow on wall, wall, scenery, floor, gray background, gradient background, multiple girls, cropped head, weapon`

### `examples/art/b1.png`（704×1344、seed 2431）

```
1girl, solo, full body, from behind, back view, standing, arms at sides, short cape coat, white and navy, short skirt, black tights, white boots, hair in low twin tails, original character, anime screencap, flat color, cel shading, clean lineart, (pure white background:1.4), isolated
```

- 追加の否定語：`text, logo, shadow on wall, wall, scenery, floor, gray background, gradient background, multiple girls, cropped head, weapon`

### `examples/art/d2.png`（768×1280、seed 2412）

```
1girl, solo, full body, dancing, arms spread wide, brown cardigan, white shirt, blue ribbon tie, plaid skirt, black thighhighs, white boots, short bob hair, original character, anime screencap, flat color, cel shading, clean lineart, (pure white background:1.4), isolated
```

- 追加の否定語：`text, logo, shadow on wall, wall, scenery, floor, gray background, gradient background, multiple girls, cropped head, weapon`

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

```
歩く子: 1girl, solo, full body, walking, side view, long green braid, white coat, red scarf, plaid skirt, black tights, loafers, (pure white background:1.4), isolated
踊る主役: 1girl, solo, full body, dancing, one leg kicked up, black ponytail, yellow ribbon, white puffer jacket, plaid skirt, white boots, (pure white background:1.4), isolated
寄り: 1girl, solo, upper body, front view, wide shot, whole head and hair fully visible, large empty white space above head, large headphones, long dark hair, brown cardigan, blue ribbon, pointing at viewer, (pure white background:1.4)
否定語: text, logo, shadow on wall, wall, scenery, floor, gray background, gradient background, cropped head, weapon
```
