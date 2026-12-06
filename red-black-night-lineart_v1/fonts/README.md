# フォント

`tools/base.css` が書体を読む。同梱のものはこのフォルダーから、同梱していないものはこのフォルダー → OS の標準の場所の順に探す。

| 役割 | 書体 | 同梱 | 入手先 | ライセンス |
|------|------|------|--------|-----------|
| 和文の明朝（題・本文） | Noto Serif JP（可変） | **同梱**（NotoSerifJP-VF.ttf） | https://fonts.google.com/noto/specimen/Noto+Serif+JP | SIL OFL 1.1（OFL_NotoSerifJP.txt） |
| 細長い欧文 | Times New Roman（Windows・macOS 標準） | なし（再配布できない） | OS 標準 | OS の使用許諾 |
| 和文のゴシック（一部） | 游ゴシック（Windows・macOS 標準。macOS は「游ゴシック体」） | なし（再配布できない） | OS 標準 | OS の使用許諾 |

- 同梱していない書体が無い環境では、ブラウザーが別の書体で代える。そのときは見本と字形が変わり、`examples/` の reference とは一致しない。
- 同梱していない書体のファイルを持っているなら、このフォルダーに同じファイル名で置けば使われる。
