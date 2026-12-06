# 素材の生成プロンプト

素材の絵は、1回につき背景1枚と盗品1枚を別々に作る。色・文字・配置は `tools/key.py`・`tools/grade.py` と `examples/cover.html`・`examples/boards.json` で付ける。文字・ロゴは絵に入れない。

## 生成の設定（見本の素材）

- Google Gemini の画像生成（2K）。見本の10枚はこれで作った。同じ画風が出せる別の画像生成で代えられる。
- 盗品は単色の地（緑 #00FF00、または盗品に緑が多いときはマゼンタ #FF00FF）で作り、`tools/key.py` で抜く。

## 見本に使った実プロンプト

### `examples/art/thief_a_bg.jpg`（夜の温室の背景、縦横比 3:4）

```
Anime-style cel-shaded illustration with crisp black linework: interior of a ransacked glass greenhouse at night, seen from a high angle, plant shelves receding symmetrically from left and right, toppled terracotta pots, spilled soil, broken glass panes, scattered leaves, red-and-white barrier tape, one small old CRT security monitor, an empty plinth in the center. Dominant deep green and dark teal palette with cream highlights, hard flash lighting. The upper quarter is darker and calmer. No people, no animals, no text, no letters, no logo.
```

### `examples/art/thief_a_obj.jpg`（夜の温室の盗品、縦横比 3:4）

```
Anime-style cel-shaded illustration with crisp black linework: a single large object group, a tall glass bell jar with one cracked side holding a rare pale glowing orchid in a brass pot, a broken padlock and a coil of rope at its base, a blank paper tag tied with string. Strong glossy reflections, hard flash lighting, slightly seen from above. The object fills the frame with a small margin, isolated on a perfectly flat solid pure magenta #FF00FF background, no floor, no cast shadow, no people, no text, no letters.
```

### `examples/art/thief_b_bg.jpg`（中古盤の店の背景、縦横比 4:5）

```
Anime-style cel-shaded illustration with crisp black linework: interior of a ransacked vintage record shop, seen from a high angle, wooden record crates and shelves receding from left and right, vinyl discs and blank sleeves scattered on the floor, a toppled turntable, broken display glass, one small old CRT security monitor. Dominant mustard yellow, burnt orange and black palette, hard flash lighting. The upper quarter is calmer. No people, no text, no letters, no logo.
```

### `examples/art/thief_b_obj.jpg`（中古盤の店の盗品、縦横比 4:5）

```
Anime-style cel-shaded illustration with crisp black linework: a single large object group, an open worn brown leather duffel bag overflowing with vinyl records in plain colored sleeves, one shining golden record standing upright in the middle, headphones hanging over the edge. Hard flash lighting, slightly seen from above. The object fills the frame with a small margin, isolated on a perfectly flat solid pure green #00FF00 background, no floor, no cast shadow, no people, no text, no letters.
```

### `examples/art/thief_c_bg.jpg`（洋菓子店の背景、縦横比 1:1）

```
Anime-style illustration with thin clean linework and soft pale coloring: interior of a ransacked patisserie, seen from a high angle, pastel display cases left and right, overturned cake boxes, scattered macarons, ribbons and crumbs on the floor, striped awnings. Dominant strawberry pink with cream and mint accents, bright shop lighting. The upper quarter is calmer. No people, no text, no letters, no logo.
```

### `examples/art/thief_c_obj.jpg`（洋菓子店の盗品、縦横比 1:1）

```
Anime-style illustration with crisp dark linework and cel shading: a single large object group, a silver cake stand holding one big slice of strawberry shortcake with three glossy strawberries, a silver cake knife, a loose pink satin ribbon and two macarons. Slightly seen from above. The object fills the frame with a small margin, isolated on a perfectly flat solid pure green #00FF00 background, no floor, no cast shadow, no people, no text, no letters.
```

### `examples/art/thief_d_bg.jpg`（天文博物館の背景、縦横比 9:16）

```
Anime-style cel-shaded illustration with crisp black linework: interior of a ransacked old observatory museum at night, tall vertical composition seen from a high angle, wooden display cabinets left and right, an open dome slit showing stars, scattered star charts, a fallen brass armillary sphere, broken glass, a red velvet rope fallen to the floor. Dominant deep navy blue with antique gold highlights, hard flash lighting. The upper quarter is calmer. No people, no text, no letters, no logo.
```

### `examples/art/thief_d_obj.jpg`（天文博物館の盗品、縦横比 1:1）

```
Anime-style cel-shaded illustration with crisp black linework: a single large object group, an antique brass telescope resting across an open dark blue velvet case, a big faceted blue gemstone lens glowing beside it, a pocket watch with a chain. Strong metallic reflections, hard flash lighting, slightly seen from above. The object fills the frame with a small margin, isolated on a perfectly flat solid pure green #00FF00 background, no floor, no cast shadow, no people, no text, no letters.
```

### `examples/art/thief_e_bg.jpg`（香水売り場の背景、縦横比 16:9）

```
Anime-style cel-shaded illustration with crisp black linework: wide view of a ransacked luxury perfume counter at night, seen from a high angle, mirrored shelves receding from left and right, toppled boxes, spilled liquid reflections, broken glass, red laser alarm lines, one small old CRT security monitor. Dominant black and deep crimson red palette, hard flash lighting. The upper third is calmer. No people, no text, no letters, no logo.
```

### `examples/art/thief_e_obj.jpg`（香水売り場の盗品、縦横比 4:3）

```
Anime-style cel-shaded illustration with crisp black linework: a single large object group, an open black leather attache case filled with faceted crimson and clear perfume bottles in red satin, one tall ruby bottle standing in the middle, a black lace glove lying over the edge. Strong glass reflections, hard flash lighting, slightly seen from above. The object fills the frame with a small margin, isolated on a perfectly flat solid pure green #00FF00 background, no floor, no cast shadow, no people, no hands, no text, no letters.
```

## 新しい題材用の型

見本の型。`<…>` を題材に替えて使う。

背景：

```
Anime-style cel-shaded illustration with crisp black linework: interior of a ransacked <場所>, seen from a high angle, <棚や陳列> receding from left and right, <散らばった品> scattered on the floor, broken glass, one small old CRT security monitor. Dominant <主な色相> palette, hard flash lighting. The upper quarter is calmer. No people, no text, no letters, no logo.
```

盗品：

```
Anime-style cel-shaded illustration with crisp black linework: a single large object group, <盗まれた品と添え物>. Strong glossy reflections, hard flash lighting, slightly seen from above. The object fills the frame with a small margin, isolated on a perfectly flat solid pure green #00FF00 background, no floor, no cast shadow, no people, no text, no letters.
```

- 明るい回は線を細く淡い塗りにする（`with thin clean linework and soft pale coloring`、照明は `bright shop lighting`）。
- 盗品に緑が多いときは地をマゼンタ（`pure magenta #FF00FF`）にし、`tools/key.py` の `KEY` を `magenta` にする。
