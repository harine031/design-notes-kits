# フォント

`tools/base.css` が書体を読む。同梱のものはこのフォルダーから、同梱していないものはこのフォルダー → OS の標準の場所の順に探す。

| 役割 | 書体 | 同梱 | 入手先 | ライセンス |
|------|------|------|--------|-----------|
| 和文の太い見出し | Dela Gothic One | **同梱**（DelaGothicOne-Regular.ttf） | https://fonts.google.com/specimen/Dela+Gothic+One | SIL OFL 1.1（OFL_DelaGothicOne.txt） |
| 欧文のラベル・日付 | Montserrat | **同梱**（montserrat-300.ttf・montserrat-500.ttf・montserrat-600.ttf・montserrat-700.ttf・montserrat-800.ttf・montserrat-900.ttf） | https://fonts.google.com/specimen/Montserrat | SIL OFL 1.1（OFL_Montserrat.txt） |
| 欧文の飾り・斜体 | Georgia（Windows・macOS 標準） | なし（再配布できない） | OS 標準 | OS の使用許諾 |

- 同梱していない書体が無い環境では、ブラウザーが別の書体で代える。そのときは見本と字形が変わり、`examples/` の reference とは一致しない。
- 同梱していない書体のファイルを持っているなら、このフォルダーに同じファイル名で置けば使われる。
