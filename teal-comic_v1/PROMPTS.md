# 素材の生成プロンプト

素材の絵（主役の1点）だけを生成し、文字・図形・質感はすべて `tools/` のスクリプトで合成する。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- Google Gemini の画像生成。同じ画風が出せる別の画像生成で代えられる。

## 見本に使った実プロンプト

### `examples/art/src_mic_toon.jpg`

```
A single vintage studio radio microphone on a small stand, toon-shaded 3D render, 2-3 tone cel shading with hard shadow edges,
sharp white specular highlights, thin dark red rim line, muted brick red (#953D3A) body with charcoal black grille and base,
three-quarter view tilted slightly, isolated on a flat plain muted teal background (#427C8E), low saturation,
no text, no logo, no characters, no other objects
```

### `examples/art/src_umbrella_toon.jpg`

```
A single closed long umbrella with a wooden J-shaped hook handle, toon-shaded 3D render, 2-3 tone cel shading with hard shadow edges,
sharp white specular highlights, thin dark red rim line, muted brick red (#953D3A) canopy, charcoal black tip and strap,
tilted diagonally, isolated on a flat plain muted teal background (#427C8E), low saturation,
no text, no logo, no characters, no other objects
```

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

主役の小物だけを生成し、文字・吹き出し・柱・帯・背景英字は合成で足す。

```
A single [SUBJECT OBJECT], toon-shaded 3D render, 2-3 tone cel shading with hard shadow edges,
sharp white specular highlights, thin dark red rim line, muted brick red (#953D3A) and charcoal black body,
isolated on flat muted teal background (#427C8E) with soft vignette, low saturation, no text, no logo, no characters
```

- 影（シルエット）を使う場合は、生成ではなく合成で主役の形を暗いティールのベタにして作る。
