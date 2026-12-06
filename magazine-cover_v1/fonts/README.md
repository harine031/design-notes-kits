# フォント

`examples/cover.html` が書体を読む。同梱のものはこのフォルダーから、同梱していないものは OS に入っているものを使う。

| 役割 | 書体 | 同梱 | 入手先 | ライセンス |
|------|------|------|--------|-----------|
| 欧文の題（一部の回） | Anton | **同梱**（Anton-Regular.ttf） | https://fonts.google.com/specimen/Anton | SIL OFL 1.1（OFL_Anton.txt） |
| 太い題（一部の回） | Dela Gothic One | **同梱**（DelaGothicOne-Regular.ttf） | https://fonts.google.com/specimen/Dela+Gothic+One | SIL OFL 1.1（OFL_DelaGothicOne.txt） |
| 欧文の見出し行・小さな文章・番号 | Montserrat | **同梱**（montserrat-500.ttf・montserrat-600.ttf・montserrat-800.ttf・montserrat-900.ttf） | https://fonts.google.com/specimen/Montserrat | SIL OFL 1.1（OFL_Montserrat.txt） |
| 和文の予備（ゴシック） | Noto Sans JP（可変） | **同梱**（NotoSansJP-VF.ttf） | https://fonts.google.com/noto/specimen/Noto+Sans+JP | SIL OFL 1.1（OFL_NotoSansJP.txt） |
| 欧文の題（一部の回） | Sitka Banner（Windows 標準の Sitka。可変フォント SitkaVF.ttf） | なし（再配布できない） | Windows 標準。無い環境では別の serif になる | OS の使用許諾 |
| 欧文の題・札の番号・時刻 | Bahnschrift（Windows 標準） | なし（再配布できない） | Windows 標準。無い環境では Montserrat で代わる | OS の使用許諾 |
| 欧文の題（一部の回）・斜体の添え書き | Georgia（Windows・macOS 標準） | なし（再配布できない） | OS 標準 | OS の使用許諾 |
| 和文の見出し・手がかりの行 | 游明朝（Windows・macOS 標準。macOS は「游明朝体」） | なし（再配布できない） | OS 標準 | OS の使用許諾 |

- 題の書体は回ごとに `examples/boards.json` の `title.font` で決める（CSS の書体指定。例 `Bahnschrift, sans-serif`）。
- 同梱していない書体が無い環境では、ブラウザーが別の書体で代える。そのときは見本と字形が変わり、`examples/` の reference とは一致しない。Windows 以外では、題を同梱の書体（Anton・Dela Gothic One・mont）にするか、手持ちの書体を `cover.html` の `@font-face` に足す。
