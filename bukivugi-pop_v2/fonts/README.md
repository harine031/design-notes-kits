# フォント

`tools/bvp.py` はこのフォルダー → OSのフォントフォルダーの順にフォントを探す。見つからないときはエラーで止まるので、下の入手先からこのフォルダーへ置く。

| 役割 | 書体 | 同梱 | 入手先 | ライセンス |
|------|------|------|--------|-----------|
| 見出し（和文）・斜めの板 | Dela Gothic One | **同梱**（DelaGothicOne-Regular.ttf） | https://fonts.google.com/specimen/Dela+Gothic+One | SIL OFL 1.1（OFL_DelaGothicOne.txt） |
| 額縁の英字・名前 | Montserrat Black | なし | https://fonts.google.com/specimen/Montserrat （Montserrat-Black.ttf か可変フォント Montserrat[wght].ttf） | SIL OFL 1.1 |
| 名前タグ | Montserrat Medium | なし | 同上（Montserrat-Medium.ttf） | SIL OFL 1.1 |
| 情報テロップ | Noto Sans JP Black | なし | https://fonts.google.com/noto/specimen/Noto+Sans+JP （NotoSansJP-Black.ttf か可変フォント） | SIL OFL 1.1 |

- 探すファイル名は `tools/bvp.py` の `FONT_CANDIDATES` に並んでいる。別名で置いたときはそこへ足す。
- Adobe Fonts を使う場合：Adobe Fonts はフォントファイルを渡さない（Creative Cloud で有効化して OS に入れる方式）。有効化すれば OS のフォントとして見つかることがある。代わりの候補は 源ノ角ゴシック JP Heavy（＝Noto Sans JP Black と同じ設計）、額縁の英字は Archivo Black（未検証）。
