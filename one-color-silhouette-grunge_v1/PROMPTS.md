# 素材の生成プロンプト

素材の絵（主役の1点）だけを生成し、文字・図形・質感はすべて `tools/` のスクリプトで合成する。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- Google Gemini の画像生成。同じ画風が出せる別の画像生成で代えられる。

## 見本に使った実プロンプト

### `examples/art/src_skater_silhouette.jpg`

```
Solid pure black silhouette of a skateboarder in mid-air doing an ollie trick, side view, arms spread for balance, knees bent,
skateboard under the feet, flat black shape with no interior detail, crisp hard edges, isolated on a plain flat pure white background,
high contrast two-tone stencil, no gradient, no shading, no ground, no shadow, no text, no logo
```

## 新しい題材用の型

見本の素材の型。題材の言葉だけを替えて使う。

```
Solid pure black silhouette of [SUBJECT in a dynamic pose], flat shape with no interior detail, crisp hard edges,
isolated on a plain flat white background, high contrast two-tone stencil, no gradient, no shading, no text, no logo
```

背景の質感を生成で作る場合：

```
Distressed screen print texture, two flat colors only: [ACCENT COLOR HEX] ink on off-white paper (#E8E5E8),
rough dry-brush streaks, ink splatter, misregistered print glitches, bold diagonal stripes, worn poster layers,
no gradient, no photo, no text, no characters
```

- 生成した画像は合成の前に、黒・白・差し色の3色へ寄せ直す（2階調化）。生成のままだと中間色が残る。
