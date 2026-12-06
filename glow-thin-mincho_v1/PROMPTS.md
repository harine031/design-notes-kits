# 素材の生成プロンプト

素材の絵は単体で作り、色・文字・配置は `tools/prep.py` と `examples/design.html` で付ける。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- 手元の画像生成（ComfyUI）。モデルは Illustrious 系のアニメ調のもの（作者の手元のモデル。同系統のモデルで代えられる）。
- KSampler：steps 28、cfg 5.5、sampler euler_ancestral、scheduler normal。
- すべてのプロンプトの先頭に付けた品質語：`masterpiece, best quality, general, safe,`
- 否定語：`nsfw, explicit, nude, cleavage, underwear, text, watermark, signature, logo, username, speech bubble, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, jpeg artifacts`（素材ごとの追加は下に書く）

## 見本に使った実プロンプト

### `examples/art/a6.png`（832×1216、seed 2706）

```
1girl, solo, full body, standing, from behind, back view, facing away, short brown bob hair, small backpack, dark navy school coat, pleated skirt, anime screencap, soft shading, original character, (white background:1.5), simple background
```

- 追加の否定語：`text, logo, shadow, scenery, gray background, multiple girls, cropped head, close-up, picture frame, border, door, face, looking back`

### `examples/art/c3.png`（896×1152、seed 2723）

```
1boy, solo, cowboy shot, sitting, from side, profile, looking back over shoulder, soft light brown short hair, round glasses, cream cardigan, quiet expression, delicate watercolor anime illustration, original character, (white background:1.5), simple background
```

- 追加の否定語：`text, logo, shadow, scenery, gray background, multiple boys, cropped head, close-up, picture frame, border, door`

### `examples/art/d4.png`（832×1216、seed 2734）

```
1girl, solo, cowboy shot, standing, from side, profile, long black hair, red knit scarf, dark navy duffel coat, looking down gently, anime screencap, soft shading, original character, (white background:1.5), simple background
```

- 追加の否定語：`text, logo, shadow, scenery, gray background, multiple girls, cropped head, close-up, picture frame, border, door`

### `examples/art/f3.png`（896×1152、seed 973）

```
no humans, seaside bench at dusk, orange sky and glittering sea, backlight, bokeh, anime background, scenery
```

- 追加の否定語：`, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

### `examples/art/s1.png`（1216×832、seed 2741）

```
scenery, no humans, quiet seaside town street with utility poles and old houses, sea in the distance, pastel evening sky, soft hazy light, film photograph, watercolor anime background
```

- 追加の否定語：`text, logo, watermark, people`

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

```
後ろ姿: 1girl, solo, full body, standing, from behind, back view, facing away, short brown bob hair, small backpack, dark navy school coat, pleated skirt, anime screencap, soft shading, (white background:1.5)
歌う人: 1girl, solo, upper body, singing passionately, eyes closed, open mouth, long dark blue hair high ponytail, black dress with ribbon, holding microphone, wide shot, (white background:1.5)
水彩の横顔: 1boy, solo, cowboy shot, sitting, from side, profile, soft light brown short hair, round glasses, cream cardigan, delicate watercolor anime illustration, (white background:1.5)
背景: scenery, no humans, quiet seaside town street with utility poles, pastel evening sky, soft hazy light, watercolor anime background
否定語: text, logo, shadow, scenery, gray background, cropped head, picture frame, border, door
```
