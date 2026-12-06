# 素材の生成プロンプト

素材の絵は単体で作り、色・文字・配置は `tools/prep.py` と `examples/design.html` で付ける。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- 手元の画像生成（ComfyUI）。モデルは Illustrious 系のアニメ調のもの（作者の手元のモデル。同系統のモデルで代えられる）。
- KSampler：steps 28、cfg 5.5、sampler euler_ancestral、scheduler normal。
- すべてのプロンプトの先頭に付けた品質語：`masterpiece, best quality, general, safe,`
- 否定語：`nsfw, explicit, nude, cleavage, underwear, text, watermark, signature, logo, username, speech bubble, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, jpeg artifacts`（素材ごとの追加は下に書く）

## 見本に使った実プロンプト

### `examples/art/a4.png`（1536×768、seed 14104）

```
1girl, solo, original character, peach pink long wavy hair, heart hair clips, frilled headband, pink knit cardigan with big white collar, mint ribbon, resting chin on both hands, elbows on table, smug smile, upper body, wide shot, character on the right side, large empty white space on the left, looking at viewer, anime illustration, detailed, soft glossy shading, pastel pink color scheme, white background, simple background
```

- 追加の否定語：`bare legs, thighs, close-up`

### `examples/art/b1.png`（1216×1024、seed 14111）

```
1girl, solo, original character, long platinum pink hair, red strawberry beret, pink frilled long dress, white socks, pink shoes, sitting sideways on the floor, long skirt spread out, holding a strawberry, smile, full body, fully clothed, wholesome, anime illustration, detailed, soft glossy shading, pastel pink color scheme, white background, simple background
```

- 追加の否定語：`bare legs, thighs`

### `examples/art/c1.png`（896×896、seed 14121）

```
1girl, solo, original character, lavender pink short bob, very big pink ribbon on head, white lace collar, pink dress, hands near cheeks, wink, bust shot, portrait, looking at viewer, anime illustration, detailed, soft glossy shading, pastel pink color scheme, white background, simple background
```

- 追加の否定語：`bare legs, thighs`

### `examples/art/d1.png`（1216×832、seed 14131）

```
1girl, solo, original character, long coral pink hair, fluffy pink pajamas with long pants, hugging a heart shaped pillow, lying on stomach, chin on pillow, sleepy smile, full body, fully clothed, wholesome, from side, anime illustration, detailed, soft glossy shading, pastel pink color scheme, white background, simple background
```

- 追加の否定語：`bare legs, thighs`

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

```
頬づえ: 1girl, solo, original character, peach pink long wavy hair, heart hair clips, frilled headband, pink knit cardigan with big white collar, mint ribbon, resting chin on both hands, elbows on table, smug smile, upper body, wide shot, anime illustration, soft glossy shading, pastel pink color scheme, white background
座り: 1girl, solo, original character, long platinum pink hair, red strawberry beret, pink frilled long dress, white socks, pink shoes, sitting sideways on the floor, long skirt spread out, holding a strawberry, full body, fully clothed, wholesome, white background
丸窓: 1girl, solo, original character, lavender pink short bob, big ribbon, white lace collar, pink dress, hands near cheeks, wink, bust shot, white background
寝そべり: 1girl, solo, original character, long coral pink hair, fluffy pink pajamas with long pants, hugging a heart shaped pillow, lying on stomach, sleepy smile, full body, fully clothed, wholesome, white background
```
