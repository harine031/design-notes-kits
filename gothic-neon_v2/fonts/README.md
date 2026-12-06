# フォント

`tools/gn.py` はこのフォルダー → OS のフォントフォルダー（Windows・ユーザー・macOS・Linux）の順にフォントを探す。

| 役割 | 書体 | 同梱 | 入手先 | ライセンス |
|------|------|------|--------|-----------|
| ネオンの題 | Noto Serif JP（可変） | **同梱**（NotoSerifJP-VF.ttf） | https://fonts.google.com/noto/specimen/Noto+Serif+JP | SIL OFL 1.1（OFL_NotoSerifJP.txt） |
| 欧文ロゴ・日付 | Montserrat Light / Regular / Medium | **同梱**（montserrat-300 / regular / 500.ttf） | https://fonts.google.com/specimen/Montserrat | SIL OFL 1.1（OFL_Montserrat.txt） |
| 歌詞・副題・日付（和文） | 游明朝 Regular | なし（再配布できない） | Windows 標準（yumin.ttf）。macOS は「游明朝体」 | OS の使用許諾 |

- 游明朝が見つからないときは、同梱の Noto Serif JP（同じくらいの太さ）で代える。そのときは見本と字形が変わるので、`examples/` の reference とバイト単位では一致しない。
- 探すファイル名は `tools/gn.py` の `FONT_FILES`。別名で置いたときはそこへ足す。
