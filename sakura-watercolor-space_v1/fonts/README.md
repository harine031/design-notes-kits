# フォント

`tools/base.css`・`tools/base_mv.css` が書体を読む。同梱のものはこのフォルダーから、同梱していないものはこのフォルダー → OS の標準の場所の順に探す。

| 役割 | 書体 | 同梱 | 入手先 | ライセンス |
|------|------|------|--------|-----------|
| 和文のゴシック（本文） | Noto Sans JP（可変） | **同梱**（NotoSansJP-VF.ttf） | https://fonts.google.com/noto/specimen/Noto+Sans+JP | SIL OFL 1.1（OFL_NotoSansJP.txt） |
| 和文の明朝（題・本文） | Noto Serif JP（可変） | **同梱**（NotoSerifJP-VF.ttf） | https://fonts.google.com/noto/specimen/Noto+Serif+JP | SIL OFL 1.1（OFL_NotoSerifJP.txt） |
| 和文の明朝（題） | 游明朝 Demibold | なし（再配布できない、または条件を確かめていない） | Windows 標準（yumindb.ttf）。macOS は「游明朝体」 | 配布元・OS の使用許諾 |

- 同梱していない書体が無い環境では、ブラウザーが別の書体で代える。そのときは見本と字形が変わり、`examples/` の reference とは一致しない。
- 同梱していない書体のファイルを持っているなら、このフォルダーに同じファイル名で置けば使われる。
