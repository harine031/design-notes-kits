# 素材の生成プロンプト

素材の絵は単体で作り、色・文字・配置は `tools/prep.py` と `examples/design.html` で付ける。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- 手元の画像生成（ComfyUI）。モデルは Illustrious 系のアニメ調のもの（作者の手元のモデル。同系統のモデルで代えられる）。
- KSampler：steps 28、cfg 5.5、sampler euler_ancestral、scheduler normal。
- すべてのプロンプトの先頭に付けた品質語：`masterpiece, best quality, general, safe,`
- 否定語：`nsfw, explicit, nude, cleavage, underwear, text, watermark, signature, logo, username, speech bubble, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, jpeg artifacts`（素材ごとの追加は下に書く）

## 見本に使った実プロンプト

- 次の素材は生成した絵ではなく、`tools/assets*.py` が生の絵から作った下ごしらえ済みのもの：`f1_cut.png`・`f2_cut.png`・`f3_cut.png`・`f4_cut.png`

### `examples/art/a1.png`（1024×896、seed 17101）

```
1girl, solo, short mint blue wolf cut hair, lime green hairpins, oversized lilac sweatshirt, half closed eyes, bored face, sitting cross legged, holding a game controller, chibi, big head, original character, thick bold black outlines, flat color, pop cartoon style, pastel pink purple and lime accents, minimal shading, simple background, white background
```

- 追加の否定語：`realistic, sketch, soft painting, gradient background, logo, brand, emblem, text, letters, halo, angel wings, double bun, pink hair`

### `examples/art/a2.png`（1024×896、seed 17102）

```
1girl, solo, short mint blue bob hair, big yellow headphones, oversized lilac sweatshirt, half closed eyes, lazy smile, lying on a big round cushion, chibi, big head, original character, thick bold black outlines, flat color, pop cartoon style, pastel pink purple and lime accents, minimal shading, simple background, white background
```

- 追加の否定語：`realistic, sketch, soft painting, gradient background, logo, brand, emblem, text, letters, halo, angel wings, double bun, pink hair`

### `examples/art/b1.png`（768×1152、seed 17121）

```
1girl, solo, long wavy lavender hair, yellow bucket hat, plain turquoise jacket, white pleated skirt, purple socks, plain yellow shoes, both arms raised over head, wink, open mouth, standing, full body, front view, original character, thick bold black outlines, flat color, pop cartoon style, pastel pink purple and lime accents, minimal shading, simple background, white background
```

- 追加の否定語：`realistic, sketch, soft painting, gradient background, logo, brand, emblem, text, letters, halo, angel wings, double bun, pink hair`

### `examples/art/c1.png`（896×1024、seed 17131）

```
1girl, solo, orange fluffy short hair, light blue pajamas, sleepy half closed eyes, yawning, hugging a pillow, upper body, chibi, original character, thick bold black outlines, flat color, pop cartoon style, pastel pink purple and lime accents, minimal shading, simple background, white background
```

- 追加の否定語：`realistic, sketch, soft painting, gradient background, logo, brand, emblem, text, letters, halo, angel wings, double bun, pink hair`

### `examples/art/c2.png`（896×1024、seed 17132）

```
1girl, solo, orange fluffy short hair, light blue pajamas, deadpan face, holding a mug, sitting, hugging knees, chibi, original character, thick bold black outlines, flat color, pop cartoon style, pastel pink purple and lime accents, minimal shading, simple background, white background
```

- 追加の否定語：`realistic, sketch, soft painting, gradient background, logo, brand, emblem, text, letters, halo, angel wings, double bun, pink hair`

### `examples/art/d3.png`（896×1024、seed 17143）

```
1girl, solo, silver blue short hair with purple streaks, big sunglasses on head, plain lime tank top, half closed eyes, tongue out, holding a plain waffle cone with blue soft serve ice cream, upper body, original character, chibi, big head, very thick bold black outlines, flat color, simple pop cartoon style, pastel pink purple and lime accents, no shading, white background
```

- 追加の否定語：`realistic, sketch, soft painting, gradient background, logo, brand, emblem, text, letters, print on shirt, paper sleeve, halo, angel wings, double bun, pink hair`

### `examples/art/f1.png`（896×1152、seed 941）

```
no humans, single melon soda float with cherry, sticker, thick black outline, flat color, pop cartoon, simple background, white background
```

- 追加の否定語：`, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

### `examples/art/f2.png`（1024×1024、seed 942）

```
no humans, single strawberry donut with sprinkles, sticker, thick black outline, flat color, pop cartoon, simple background, white background
```

- 追加の否定語：`, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

### `examples/art/f3.png`（1024×1024、seed 943）

```
no humans, stack of pancakes with syrup and butter, sticker, thick black outline, flat color, pop cartoon, simple background, white background
```

- 追加の否定語：`, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

### `examples/art/f4.png`（1024×1024、seed 944）

```
no humans, single pink retro alarm clock, sticker, thick black outline, flat color, pop cartoon, simple background, white background
```

- 追加の否定語：`, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

### `examples/art/m1.png`（768×768、seed 17111）

```
no humans, round blue frog mascot creature, sleepy spiral eyes, arms up, cute simple monster, original character, thick bold black outlines, flat color, pop cartoon style, pastel pink purple and lime accents, minimal shading, simple background, white background
```

- 追加の否定語：`realistic, sketch, soft painting, gradient background, logo, brand, emblem, text, letters, halo, angel wings, double bun, pink hair, 1girl`

### `examples/art/m2.png`（768×768、seed 17112）

```
no humans, white round seal mascot creature, laughing closed eyes, arms up, cute simple, original character, thick bold black outlines, flat color, pop cartoon style, pastel pink purple and lime accents, minimal shading, simple background, white background
```

- 追加の否定語：`realistic, sketch, soft painting, gradient background, logo, brand, emblem, text, letters, halo, angel wings, double bun, pink hair, 1girl`

### `examples/art/m3.png`（768×768、seed 17113）

```
no humans, purple bat mascot creature, big round eyes, cute simple, front view, original character, thick bold black outlines, flat color, pop cartoon style, pastel pink purple and lime accents, minimal shading, simple background, white background
```

- 追加の否定語：`realistic, sketch, soft painting, gradient background, logo, brand, emblem, text, letters, halo, angel wings, double bun, pink hair, 1girl`

### `examples/art/m4.png`（768×768、seed 17114）

```
no humans, light green dinosaur mascot creature, smug face, cute simple, front view, original character, thick bold black outlines, flat color, pop cartoon style, pastel pink purple and lime accents, minimal shading, simple background, white background
```

- 追加の否定語：`realistic, sketch, soft painting, gradient background, logo, brand, emblem, text, letters, halo, angel wings, double bun, pink hair, 1girl`

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

素材は単体で作り、色・文字・配置は合成する。

```
寝そべり: 1girl, solo, short mint blue bob hair, big yellow headphones, oversized lilac sweatshirt, half closed eyes, lazy smile, lying on a big round cushion, chibi, big head, original character, thick bold black outlines, flat color, pop cartoon style, white background
立ち: 1girl, solo, long wavy lavender hair, yellow bucket hat, plain turquoise jacket, white pleated skirt, purple socks, both arms raised, wink, full body, flat color, white background
あくび: 1girl, solo, fluffy short hair, light blue pajamas, sleepy half closed eyes, yawning, hugging a pillow, chibi, thick bold black outlines, flat color, white background
寄り: 1girl, solo, silver blue short hair with purple streaks, big sunglasses on head, plain tank top, half closed eyes, tongue out, holding a plain waffle cone with soft serve, upper body, flat color, white background
生き物: no humans, round mascot creature, arms up, cute simple, thick bold black outlines, flat color, white background
```
