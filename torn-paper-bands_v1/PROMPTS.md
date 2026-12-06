# 素材の生成プロンプト

素材の絵は単体で作り、色・文字・配置は `tools/prep.py` と `examples/design.html` で付ける。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- 手元の画像生成（ComfyUI）。モデルは Illustrious 系のアニメ調のもの（作者の手元のモデル。同系統のモデルで代えられる）。
- KSampler：steps 28、cfg 5.5、sampler euler_ancestral、scheduler normal。
- すべてのプロンプトの先頭に付けた品質語：`masterpiece, best quality, general, safe,`
- 否定語：`nsfw, explicit, nude, cleavage, underwear, text, watermark, signature, logo, username, speech bubble, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, jpeg artifacts`（素材ごとの追加は下に書く）

## 見本に使った実プロンプト

### `examples/art/f1.png`（1152×896、seed 961）

```
no humans, single retro portable cassette radio, teal color, product, centered, clean lineart, anime style cel shading, simple background, white background
```

- 追加の否定語：`, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

### `examples/art/f2.png`（896×1152、seed 962）

```
no humans, single ornate perfume bottle with ribbon, purple, product, centered, clean lineart, anime style cel shading, simple background, white background
```

- 追加の否定語：`, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

### `examples/art/f3.png`（768×1344、seed 963）

```
no humans, night sky, large telescope on a grassy hill, silhouette trees, huge pale moon, shooting stars, deep blue, anime background, scenery
```

- 追加の否定語：`, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

### `examples/art/g1.png`（1024×1024、seed 2301）

```
1girl, solo, upper body, short teal hair, aqua eyes, headphones around neck, white shirt, dark teal cardigan, teal ribbon, one hand raised near face, slight smile, looking at viewer, original character, high detail anime illustration, sharp lineart, cel shading, (pure white background:1.4), isolated
```

- 追加の否定語：`text, logo, name tag, scenery, floor, gray background, gradient background, multiple girls, cropped head`

### `examples/art/k5.png`（704×1344、seed 2331）

```
1girl, solo, full body, standing, long crimson hair, red eyes, black short jacket, red plaid skirt, black boots, arms crossed, confident smile, original character, high detail anime illustration, sharp lineart, cel shading, (pure white background:1.4), isolated
```

- 追加の否定語：`weapon, gun, rifle, staff, holding, text, logo, scenery, floor, gray background, multiple girls`

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

```
放送の子: 1girl, solo, upper body, short teal hair, aqua eyes, headphones around neck, white shirt, dark teal cardigan, teal ribbon, one hand raised near face, (pure white background:1.4), isolated
店番: 1girl, solo, upper body, purple long hair, violet eyes, witch hat, black and purple dress, lace choker, both hands raised in claw pose, open mouth smile, fang
立ち姿: 1girl, solo, full body, standing, long crimson hair, black short jacket, red plaid skirt, black boots, arms crossed
否定語: text, logo, name tag, scenery, floor, gray background, shadow, wall, tripod, weapon
```
