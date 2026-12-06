# 素材の生成プロンプト

素材の絵は単体で作り、色・文字・配置は `tools/prep.py` と `examples/design.html` で付ける。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- 手元の画像生成（ComfyUI）。モデルは Illustrious 系のアニメ調のもの（作者の手元のモデル。同系統のモデルで代えられる）。
- KSampler：steps 28、cfg 5.5、sampler euler_ancestral、scheduler normal。
- すべてのプロンプトの先頭に付けた品質語：`masterpiece, best quality, general, safe,`
- 否定語：`nsfw, explicit, nude, cleavage, underwear, text, watermark, signature, logo, username, speech bubble, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, jpeg artifacts`（素材ごとの追加は下に書く）

## 見本に使った実プロンプト

### `examples/art/a3.png`（1344×768、seed 9103）

```
1girl, solo, original character, very long wavy black hair spreading widely across the frame, long flowing translucent white scarf, navy long dress, floating underwater, reclining diagonally, drifting, looking at viewer, slight smile, bubbles, limited color palette, ultramarine blue, navy, pale cream white, painterly illustration, glowing white light behind, intricate flowing strands, full body, from side
```

### `examples/art/b1.png`（896×1152、seed 9131）

```
no humans, underwater scenery, deep sea, light rays from the surface, drifting jellyfish, floating bubbles, dark navy blue, painterly, soft focus, quiet, vast empty water
```

### `examples/art/c5.png`（1152×1152、seed 9115）

```
1girl, solo, original character, very long loose hair flowing across the whole frame, floating hair strands, high collar knit, face close-up, head tilted, looking at viewer, half-closed eyes, hand near chin, monochrome, greyscale, detailed lineart, painterly shading, simple background, white background, anime illustration
```

- 追加の否定語：`grey background, frame, ink splatter, black nails, realistic, photo`

### `examples/art/d1.png`（1024×1024、seed 9121）

```
1girl, solo, original character, auburn twin braids, sailor collar dress, floating underwater, curled up, hugging a glass bottle, eyes closed, braids drifting, bubbles, dark deep sea, blue light, ultramarine and lavender color scheme, painterly illustration, upper body
```

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

```
水中人物: 1girl, solo, original character, very long wavy black hair spreading widely across the frame, long flowing translucent white scarf, floating underwater, reclining diagonally, drifting, looking at viewer, bubbles, ultramarine blue, navy, pale cream white, painterly illustration, glowing white light behind, full body, from side
2色化の元: 1girl, solo, original character, very long loose hair flowing across the whole frame, high collar knit, face close-up, head tilted, half-closed eyes, hand near chin, monochrome, greyscale, detailed lineart, painterly shading, simple background, white background
円窓: 1girl, solo, original character, auburn twin braids, sailor collar dress, floating underwater, curled up, hugging a glass bottle, eyes closed, bubbles, dark deep sea, ultramarine and lavender color scheme, painterly illustration
背景: no humans, underwater scenery, deep sea, light rays from the surface, drifting jellyfish, floating bubbles, dark navy blue, painterly, vast empty water
```
