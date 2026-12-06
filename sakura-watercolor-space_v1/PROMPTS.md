# 素材の生成プロンプト

素材の絵は単体で作り、色・文字・配置は `tools/prep.py` と `examples/design.html` で付ける。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- 手元の画像生成（ComfyUI）。モデルは Illustrious 系のアニメ調のもの（作者の手元のモデル。同系統のモデルで代えられる）。
- KSampler：steps 28、cfg 5.5、sampler euler_ancestral、scheduler normal。
- すべてのプロンプトの先頭に付けた品質語：`masterpiece, best quality, general, safe,`
- 否定語：`nsfw, explicit, nude, cleavage, underwear, text, watermark, signature, logo, username, speech bubble, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, jpeg artifacts`（素材ごとの追加は下に書く）

## 見本に使った実プロンプト

- 次の素材は生成した絵ではなく、`tools/assets*.py` が生の絵から作った下ごしらえ済みのもの：`a1_f.png`・`b1_w.png`・`c_wash.png`・`d1_f.png`・`e_win.png`

### `examples/art/a1.png`（1344×768、seed 12101）

```
1girl, solo, original character, long wavy light brown hair, beige knit cardigan, white blouse, long skirt, holding a letter envelope against chest, gentle smile, looking at viewer, upper body, positioned on the left side, blue sky, soft watercolor illustration, pastel colors, lavender and pale pink and light blue, dappled sunlight, cherry blossoms, spring, gentle, painterly, thin lineart
```

### `examples/art/b1.png`（896×1152、seed 12111）

```
no humans, scenery, riverside embankment, white guard fence, utility pole, power lines, cherry blossom trees, wide pale blue sky with clouds, bicycle leaning on fence, soft watercolor illustration, pastel colors, lavender and pale pink and light blue, dappled sunlight, cherry blossoms, spring, gentle, painterly, thin lineart
```

### `examples/art/d1.png`（768×1344、seed 12121）

```
scenery, vertical composition, huge pale blue sky, cherry blossom branches at the top, utility pole and power lines, 1boy with backpack seen from behind, small figure at the bottom, rooftops, soft watercolor illustration, pastel colors, lavender and pale pink and light blue, dappled sunlight, cherry blossoms, spring, gentle, painterly, thin lineart
```

### `examples/art/x1.png`（1344×768、seed 12131）

```
no humans, cherry blossom tree trunk and branches, close-up, full of blossoms, backlight, muted lavender purple shade, soft watercolor illustration, pastel colors, lavender and pale pink and light blue, dappled sunlight, cherry blossoms, spring, gentle, painterly, thin lineart
```

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

素材は単体で作り、色・文字・配置は合成する。

```
人物と空: 1girl, solo, original character, long wavy light brown hair, beige knit cardigan, white blouse, long skirt, holding a letter envelope against chest, gentle smile, looking at viewer, upper body, positioned on the left side, blue sky, soft watercolor illustration, pastel colors, lavender and pale pink and light blue, dappled sunlight, cherry blossoms, spring, painterly, thin lineart
川辺: no humans, riverside path, cherry blossom trees, wooden fence, utility pole, power lines, bicycle, distant mountains, wide sky with soft clouds, soft watercolor illustration, pastel colors, lavender and pale pink and light blue, painterly
道: 2others, from behind, small figures walking, cherry blossom branches overhead, utility pole, many power lines, wide blue sky, looking up, vertical composition, soft watercolor illustration, pastel lavender and pink, painterly
幹の寄り: no humans, close-up of cherry tree trunk and branches, blossoms, soft focus, pale lavender haze, watercolor, painterly
```
