# 素材の生成プロンプト

素材の絵は単体で作り、色・文字・配置は `tools/prep.py` と `examples/design.html` で付ける。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- 手元の画像生成（ComfyUI）。モデルは Illustrious 系のアニメ調のもの（作者の手元のモデル。同系統のモデルで代えられる）。
- KSampler：steps 28、cfg 5.5、sampler euler_ancestral、scheduler normal。
- すべてのプロンプトの先頭に付けた品質語：`masterpiece, best quality, general, safe,`
- 否定語：`nsfw, explicit, nude, cleavage, underwear, text, watermark, signature, logo, username, speech bubble, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, jpeg artifacts`（素材ごとの追加は下に書く）

## 見本に使った実プロンプト

### `examples/art/r1.png`（1344×896、seed 1021）

```
no humans, quiet study desk by window, cup of tea with steam, small lamp, dead leaves on floor, muted olive grey and beige, pencil hatching, sketchy lineart, paper texture, melancholic, still life, indoors
```

- 追加の否定語：`vivid color, screen, monitor, picture frame, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

### `examples/art/r2.png`（896×1152、seed 1022）

```
no humans, old film projector on wooden table in dark room, beam of light, dust, muted olive grey, pencil hatching, sketchy lineart, paper texture, still life
```

- 追加の否定語：`vivid color, screen, monitor, picture frame, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

### `examples/art/r3.png`（1024×1024、seed 1023）

```
no humans, music stand with sheet music, wooden stool, dried flowers, plain wall, muted olive grey and beige, pencil hatching, sketchy lineart, paper texture, still life
```

- 追加の否定語：`vivid color, screen, monitor, picture frame, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

### `examples/art/r4.png`（768×1344、seed 1024）

```
no humans, single old wooden chair beside tall window, soft light, fallen brown leaves, empty room, muted olive grey, pencil hatching, sketchy lineart, paper texture
```

- 追加の否定語：`vivid color, screen, monitor, picture frame, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

```
窓辺の机: no humans, quiet study desk by window, cup of tea with steam, small lamp, dead leaves on floor, muted olive grey and beige, pencil hatching, sketchy lineart, paper texture, melancholic, still life, indoors
映写機: no humans, old film projector on wooden table in dark room, beam of light, dust, muted olive grey, pencil hatching, sketchy lineart, paper texture, still life
譜面台: no humans, music stand with sheet music, wooden stool, dried flowers, plain wall, muted olive grey and beige, pencil hatching, sketchy lineart, paper texture, still life
窓辺の椅子: no humans, single old wooden chair beside tall window, soft light, fallen brown leaves, empty room, muted olive grey, pencil hatching, sketchy lineart, paper texture
否定語（追加分）: vivid color, screen, monitor, picture frame, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands
```
