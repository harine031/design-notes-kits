# フォント

`tools/base.css` が書体を読む。同梱のものはこのフォルダーから、同梱していないものはこのフォルダー → OS の標準の場所の順に探す。

| 役割 | 書体 | 同梱 | 入手先 | ライセンス |
|------|------|------|--------|-----------|
| 欧文のラベル・日付 | Montserrat | **同梱**（montserrat-300.ttf・montserrat-500.ttf・montserrat-600.ttf・montserrat-700.ttf・montserrat-800.ttf・montserrat-900.ttf） | https://fonts.google.com/specimen/Montserrat | SIL OFL 1.1（OFL_Montserrat.txt） |
| 和文のゴシック（一部） | 游ゴシック（Windows・macOS 標準。macOS は「游ゴシック体」） | なし（再配布できない） | OS 標準 | OS の使用許諾 |

- 同梱していない書体が無い環境では、ブラウザーが別の書体で代える。そのときは見本と字形が変わり、`examples/` の reference とは一致しない。
- 同梱していない書体のファイルを持っているなら、このフォルダーに同じファイル名で置けば使われる。
