# 素材の生成プロンプト

素材の絵は単体で作り、色・文字・配置は `tools/prep.py` と `examples/design.html` で付ける。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- 手元の画像生成（ComfyUI）。モデルは Illustrious 系のアニメ調のもの（作者の手元のモデル。同系統のモデルで代えられる）。
- KSampler：steps 28、cfg 5.5、sampler euler_ancestral、scheduler normal。
- すべてのプロンプトの先頭に付けた品質語：`masterpiece, best quality, general, safe,`
- 否定語：`nsfw, explicit, nude, cleavage, underwear, text, watermark, signature, logo, username, speech bubble, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, jpeg artifacts`（素材ごとの追加は下に書く）

## 見本に使った実プロンプト

### `examples/art/a1.png`（1344×768、seed 6101）

```
1girl, solo, original character, short black hair with white streak, two hairclips, white shirt, loose necktie, suspenders, lying on the floor surrounded by flying manuscript papers, holding a dip pen, from above, dutch angle, looking at viewer, smirk, monochrome, greyscale, spot color, red eyes, manga, screentone, hatching, detailed background, desk, bookshelf, high contrast, ink drawing
```

### `examples/art/b2.png`（896×1152、seed 6202）

```
eye focus, extreme close-up, single eye, wide open eye, strands of hair across, monochrome, greyscale, manga, pen and ink, crosshatching, screentone, detailed iris, dark shading, high contrast
```

### `examples/art/c2.png`（1344×704、seed 6302）

```
1girl, solo, original character, face focus, close-up, shaded face, shadow, looking sideways at viewer, narrowed eyes, red eyes, long black hair, blunt bangs, finger on lips, monochrome, greyscale, spot color, manga, screentone, heavy shadows, high contrast
```

### `examples/art/d1.png`（1152×896、seed 6401）

```
1girl, solo, original character, high ponytail, track and field uniform, long shorts, sports shirt, running, sprinting, dynamic pose, from side, determined, sweat, red eyes, monochrome, greyscale, spot color, manga, screentone, white background, ink drawing
```

### `examples/art/d3.png`（1152×704、seed 6403）

```
1girl, solo, original character, high ponytail, face focus, close-up, panting, sweat drops, clenched teeth, looking ahead, red eyes, monochrome, greyscale, spot color, manga, screentone, speed lines, high contrast
```

### `examples/art/f2.png`（896×1344、seed 922）

```
no humans, empty school library, tall bookshelves, ladder, one red apple on table, monochrome, manga background, screentone, detailed lineart, hatching, from above
```

- 追加の否定語：`color, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

```
俯瞰密画: 1girl, solo, original character, short black hair, two hairclips, white shirt, loose necktie, suspenders, lying among flying manuscript papers, holding a dip pen, from above, dutch angle, looking at viewer, smirk, monochrome, greyscale, spot color, red eyes, manga, screentone, hatching, detailed background, ink drawing
大目: eye focus, extreme close-up, single eye, wide open eye, strands of hair across, monochrome, greyscale, manga, pen and ink, crosshatching, screentone, detailed iris, dark shading, high contrast
黒帯コマ: 1girl, solo, original character, face focus, close-up, shaded face, shadow, looking sideways at viewer, narrowed eyes, red eyes, long black hair, blunt bangs, finger on lips, monochrome, greyscale, spot color, manga, screentone, heavy shadows
枠コマ: 1girl, solo, original character, high ponytail, track and field uniform, running, sprinting, dynamic pose, from side, determined, sweat, red eyes, monochrome, greyscale, spot color, manga, screentone, white background, ink drawing
```
