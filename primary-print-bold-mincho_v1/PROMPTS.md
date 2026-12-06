# 素材の生成プロンプト

素材の絵は単体で作り、色・文字・配置は `tools/prep.py` と `examples/design.html` で付ける。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- 手元の画像生成（ComfyUI）。モデルは Illustrious 系のアニメ調のもの（作者の手元のモデル。同系統のモデルで代えられる）。
- KSampler：steps 28、cfg 5.5、sampler euler_ancestral、scheduler normal。
- すべてのプロンプトの先頭に付けた品質語：`masterpiece, best quality, general, safe,`
- 否定語：`nsfw, explicit, nude, cleavage, underwear, text, watermark, signature, logo, username, speech bubble, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, jpeg artifacts`（素材ごとの追加は下に書く）

## 見本に使った実プロンプト

### `examples/art/b.png`（1024×1152、seed 3401、生成時の名前 bw）

```
masterpiece, best quality, monochrome, greyscale, manga style, thick bold lineart, screentone, hatching, high contrast, 1man, solo, upper body, japanese comedian storyteller, black haori kimono, holding closed folding fan raised, lively expression, big open mouth laughing, thick eyebrows, short hair, (simple white background:1.6)
```

- 追加の否定語：`text, logo, speech bubble, shadow, floor, scenery, gray background, gradient background, cropped head, picture frame, border, blood, notebook, sketchbook, photo, pen, desk, paper, scared, sweat`

### `examples/art/d.png`（768×1344、seed 3361、生成時の名前 dx）

```
masterpiece, best quality, anime illustration, 1girl, solo, full body, standing, facing viewer, one hand reaching toward viewer with open palm, gentle smile, long hair in low side braid, long sleeved long dress, manga style, clean bold lineart, (white background:1.5)
```

- 追加の否定語：`text, logo, speech bubble, print on clothes, shadow, floor, scenery, gray background, cropped head, picture frame, border, blood`

### `examples/art/j.png`（768×1152、seed 3432、生成時の名前 jy）

```
masterpiece, best quality, monochrome, greyscale, ink drawing, thick bold lineart, hatching, detailed engraving, high contrast, no humans, giant jellyfish with long flowing tentacles, full body, (simple white background:1.6)
```

- 追加の否定語：`text, logo, signature, stamp, shadow, floor, scenery, gray background, gradient background, picture frame, border, human, blood`

### `examples/art/k.png`（768×1152、seed 3331、生成時の名前 kx）

```
masterpiece, best quality, monochrome, greyscale, manga style, ink drawing, thick bold lineart, screentone, hatching, high contrast, no humans, tyrannosaurus skull fossil, side view, detailed engraving, (white background:1.5)
```

- 追加の否定語：`text, logo, speech bubble, print on clothes, shadow, floor, scenery, gray background, cropped head, picture frame, border, blood`

### `examples/art/nx.png`（768×1152、seed 3351）

```
masterpiece, best quality, monochrome, greyscale, manga style, ink drawing, thick bold lineart, screentone, hatching, high contrast, no humans, deep sea anglerfish, sharp teeth, glowing lure, detailed engraving, (white background:1.5)
```

- 追加の否定語：`text, logo, speech bubble, print on clothes, shadow, floor, scenery, gray background, cropped head, picture frame, border, blood`

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

```
料理人: 1man, solo, upper body, chef, holding a frying pan, confident smirk, slicked back pink hair, dark blue double breasted chef coat, manga coloring, bold black lineart, hatching, (white background:1.5)
小ゴマの顔: portrait, close-up, 1girl, surprised, short black hair with hair clip, white chef coat, manga coloring, bold black lineart, flat color
噺家: monochrome, manga style, screentone, hatching, 1man, solo, upper body, storyteller, black haori kimono, folding fan, big open mouth laughing, (simple white background:1.6)
生き物: monochrome, ink drawing, thick bold lineart, detailed engraving, no humans, anglerfish, (white background:1.5)
手を差し出す人: 1girl, solo, full body, standing, one hand reaching toward viewer, long hair in low side braid, long dress, manga style, clean bold lineart
否定語: text, logo, speech bubble, notebook, sketchbook, photo, gray background, gradient background, picture frame, border, blood
```
