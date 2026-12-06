# フォント

`tools/base.css` が書体を読む。同梱のものはこのフォルダーから、同梱していないものはこのフォルダー → OS の標準の場所の順に探す。

| 役割 | 書体 | 同梱 | 入手先 | ライセンス |
|------|------|------|--------|-----------|
| 手書き風の和文 | UD デジタル 教科書体 N | なし（再配布できない） | Windows 10 / 11 標準（UDDigiKyokashoN-R.ttc・-B.ttc） | OS の使用許諾 |
| 和文の明朝（題・本文） | Noto Serif JP（可変） | **同梱**（NotoSerifJP-VF.ttf） | https://fonts.google.com/noto/specimen/Noto+Serif+JP | SIL OFL 1.1（OFL_NotoSerifJP.txt） |
| 欧文の飾り・斜体 | Georgia（Windows・macOS 標準） | なし（再配布できない） | OS 標準 | OS の使用許諾 |
| 和文の明朝（一部） | 游明朝（Windows・macOS 標準。macOS は「游明朝体」） | なし（再配布できない） | OS 標準 | OS の使用許諾 |

- 同梱していない書体が無い環境では、ブラウザーが別の書体で代える。そのときは見本と字形が変わり、`examples/` の reference とは一致しない。
- 同梱していない書体のファイルを持っているなら、このフォルダーに同じファイル名で置けば使われる。
