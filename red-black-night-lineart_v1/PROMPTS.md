# 素材の生成プロンプト

素材の絵は単体で作り、色・文字・配置は `tools/prep.py` と `examples/design.html` で付ける。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- 手元の画像生成（ComfyUI）。モデルは Illustrious 系のアニメ調のもの（作者の手元のモデル。同系統のモデルで代えられる）。
- KSampler：steps 28、cfg 5.5、sampler euler_ancestral、scheduler normal。
- すべてのプロンプトの先頭に付けた品質語：`masterpiece, best quality, general, safe,`
- 否定語：`nsfw, explicit, nude, cleavage, underwear, text, watermark, signature, logo, username, speech bubble, worst quality, low quality, bad anatomy, bad hands, extra fingers, missing fingers, jpeg artifacts`（素材ごとの追加は下に書く）

## 見本に使った実プロンプト

### `examples/art/f2.png`（1024×1152、seed 952）

```
no humans, antique pocket watch with chain and a wine bottle and roses, still life, monochrome, lineart, thick bold lineart, detailed, simple background, white background
```

- 追加の否定語：`, 1girl, 1boy, person, people, human, face, character, animal, mascot, hands`

### `examples/art/r1.png`（1216×832、seed 2201）

```
1boy, solo, lying on side, curled up, resting head on arm, full body, long black hair with white inner color, red eyes, oversized white jacket with red straps, black shirt, black shorts, white loose socks, grey platform shoes, looking at viewer, original character, flat color, limited palette, monochrome with red accents, bold clean lineart, cel shading, (pure white background:1.4), isolated
```

- 追加の否定語：`text, logo, animal ears, tail, scenery, floor, gray background, gradient, blue, green, brown`

### `examples/art/s2.png`（704×1344、seed 2212）

```
1girl, solo, standing, full body, from front, short white bob hair, red eyes, black masquerade mask in hand, white tailored jacket, black skirt, red straps, white long boots, original character, flat color, limited palette, monochrome with red accents, thin clean lineart, (pure white background:1.4), isolated
```

- 追加の否定語：`text, logo, animal ears, scenery, floor, gray background, gradient, blue, green`

### `examples/art/t3.png`（896×1152、seed 2241）

```
1girl, solo, from side, upper body, talking on phone, holding black corded telephone receiver against her ear, closed eyes, long black hair tucked behind ear, white high collar blouse, original character, monochrome, bold clean black lineart, spot black, flat shading, (pure white background:1.4), isolated
```

- 追加の否定語：`headphones, headset, microphone, text, logo, color, screentone, gray background, scenery, smartphone, fan`

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

```
寝そべる: 1girl, solo, lying on side, curled up, resting head on arm, full body, long black hair, red eyes, oversized white jacket with red straps, black shorts, white loose socks, grey platform shoes, flat color, limited palette, monochrome with red accents, bold clean lineart, (pure white background:1.4), isolated
仮面: 1girl, solo, standing, full body, short white bob hair, red eyes, black masquerade mask, white tailored jacket, black skirt, white long boots, monochrome with red accents, thin clean lineart, (pure white background:1.4)
小さな線画: 1girl, solo, standing, full body, twin braids, waitress uniform, long apron, holding round tray, monochrome, lineart, thin black lines, white fill, (pure white background:1.4)
受話器: 1girl, solo, from side, upper body, holding black corded telephone receiver against her ear, closed eyes, long black hair, white high collar blouse, monochrome, bold clean black lineart, spot black, (pure white background:1.4)
否定語: text, logo, animal ears, tail, scenery, floor, gray background, headphones, smartphone
```
