# 素材の生成プロンプト

素材の絵は単体で作り、色・文字・配置は `tools/prep.py` と `examples/design.html` で付ける。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- 手元の画像生成（ComfyUI）。モデルは Illustrious 系のアニメ調のもの（作者の手元のモデル。同系統のモデルで代えられる）。
- KSampler：steps 28、cfg 5.5、sampler euler_ancestral、scheduler normal。
- すべてのプロンプトの先頭に付けた品質語：`masterpiece, best quality, general, safe,`
- 否定語：`nsfw, explicit, nude, cleavage, underwear, text, watermark, signature, logo, username, speech bubble, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, jpeg artifacts`（素材ごとの追加は下に書く）

## 見本に使った実プロンプト

### `examples/art/bg1.png`（1344×768、seed 7101）

```
no humans, scenery, fisheye lens, wide angle, narrow pedestrian passage under a steel railway bridge, girders overhead, chain-link fence, guard rail, bollards, concrete tiled wall, vanishing point, monochrome, greyscale, lineart, manga background, ink drawing, high contrast, screentone, white ground, hard shadows
```

### `examples/art/bg2.png`（1344×768、seed 7103）

```
no humans, scenery, fisheye lens, underpass walkway, steel girders ceiling, long chain-link fence on the right, concrete wall on the left, bollards, tunnel exit with white light, monochrome, greyscale, thin lineart, manga background, ink drawing, high contrast, screentone
```

### `examples/art/bg3.png`（832×1216、seed 7201）

```
no humans, scenery, fisheye lens, subway station stairway seen from the bottom, handrails, tiled walls, ceiling pipes, fluorescent lights, monochrome, greyscale, thin lineart, manga background, ink drawing, high contrast, screentone
```

### `examples/art/ch1.png`（1024×1152、seed 7301）

```
1girl, solo, original character, short silver hair, headphones around neck, oversized black hoodie, from above, fisheye, leaning forward, one hand reaching toward viewer, looking up at viewer, grin, monochrome, greyscale, spot color, magenta eyes, screentone, lineart, white background, simple background, upper body
```

### `examples/art/ch2.png`（1024×1152、seed 7302）

```
1girl, solo, original character, short silver hair, wolf cut, headphones around neck, oversized black hoodie, from above, perspective, finger to mouth, looking up at viewer, smirk, monochrome, greyscale, spot color, magenta eyes, screentone, lineart, white background, simple background, upper body
```

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

```
通路: no humans, scenery, fisheye lens, wide angle, narrow pedestrian passage under a steel railway bridge, girders overhead, chain-link fence, guard rail, bollards, concrete tiled wall, vanishing point, monochrome, greyscale, lineart, manga background, ink drawing, high contrast, screentone
駅の階段: no humans, scenery, fisheye lens, subway station stairway seen from the bottom, handrails, tiled walls, ceiling pipes, monochrome, greyscale, thin lineart, manga background, ink drawing, screentone
人物: 1girl, solo, original character, short silver hair, headphones around neck, oversized black hoodie, from above, fisheye, leaning forward, one hand reaching toward viewer, looking up at viewer, grin, monochrome, greyscale, spot color, magenta eyes, screentone, lineart, white background
```
