# 素材の生成プロンプト

素材の絵は単体で作り、色・文字・配置は `tools/prep.py` と `examples/design.html` で付ける。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- 手元の画像生成（ComfyUI）。モデルは Illustrious 系のアニメ調のもの（作者の手元のモデル。同系統のモデルで代えられる）。
- KSampler：steps 28、cfg 5.5、sampler euler_ancestral、scheduler normal。
- すべてのプロンプトの先頭に付けた品質語：`masterpiece, best quality, general, safe,`
- 否定語：`nsfw, explicit, nude, cleavage, underwear, text, watermark, signature, logo, username, speech bubble, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, jpeg artifacts`（素材ごとの追加は下に書く）

## 見本に使った実プロンプト

### `examples/art/a2.png`（1152×896、seed 11102）

```
1girl, solo, original character, short black bob hair, large round glasses, white cardigan over navy dress, raising drumsticks, laughing, upper body, dutch angle, pale colors, high key, thin lineart, white background, simple background
```

### `examples/art/c1.png`（1024×1024、seed 11121）

```
1boy, solo, original character, cap, wide pants, jumping with skateboard, mid-air, dynamic pose, full body, white background, simple background
```

### `examples/art/f1.png`（1024×1024、seed 931）

```
no humans, single vintage film camera, product, centered, simple background, white background, clean lineart, cel shading
```

- 追加の否定語：`, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

### `examples/art/f2.png`（1024×1024、seed 932）

```
no humans, single pair of over-ear headphones, white and light blue, product, centered, simple background, white background, clean lineart, cel shading
```

- 追加の否定語：`, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

```
白地の人物: 1girl, solo, original character, short black bob hair, large round glasses, white cardigan over navy dress, raising drumsticks, laughing, upper body, dutch angle, pale colors, high key, thin lineart, white background
影絵の元: 1boy, solo, original character, messy hair, headphones, hoodie, resting chin on hand, holding pen, looking at viewer, upper body, white background
ベタ影の元: 1boy, solo, original character, cap, wide pants, jumping with skateboard, mid-air, dynamic pose, full body, white background
同心円の人影: 1girl, solo, original character, ponytail, sportswear, stretching, arms raised high, side bend, full body, white background
```
