# フォント

`tools/` のスクリプトが書体を読む。このフォルダー → OS の書体の場所（Windows・macOS・Linux）の順に探す。

| 役割 | 書体 | 同梱 | 入手先 | ライセンス |
|------|------|------|--------|-----------|
| 欧文の太い見出し | Anton | **同梱**（Anton-Regular.ttf） | https://fonts.google.com/specimen/Anton | SIL OFL 1.1（OFL_Anton.txt） |
| 和文の太い見出し | Dela Gothic One | **同梱**（DelaGothicOne-Regular.ttf） | https://fonts.google.com/specimen/Dela+Gothic+One | SIL OFL 1.1（OFL_DelaGothicOne.txt） |
| 和文・欧文の題と小さな文字 | GN-キルゴUかなO | なし（作者の許可なく再配布できない） | 作者（名残雪）の配布元から入手する（紹介記事：https://forest.watch.impress.co.jp/docs/review/704470.html）。ファイル名 GN-KillGothic-U-KanaO.ttf | 作者の使用許諾（個人・商用の利用は無料） |

- GN-キルゴUかなO が無いときは、同梱の Dela Gothic One で代えて書き出す（そのとき見本と字形が変わり、`examples/` の reference とは一致しない。代えたことは書き出しのときに表示される）。
- 入手したら、このフォルダーに `GN-KillGothic-U-KanaO.ttf` の名前で置けば使われる（OS に入れてもよい）。
