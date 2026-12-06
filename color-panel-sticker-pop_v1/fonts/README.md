# フォント

`tools/base.css`・`tools/base_mv.css` が書体を読む。同梱のものはこのフォルダーから、同梱していないものはこのフォルダー → OS の標準の場所の順に探す。

| 役割 | 書体 | 同梱 | 入手先 | ライセンス |
|------|------|------|--------|-----------|
| 欧文の太い見出し | Anton | **同梱**（Anton-Regular.ttf） | https://fonts.google.com/specimen/Anton | SIL OFL 1.1（OFL_Anton.txt） |
| 和文の太い見出し | Dela Gothic One | **同梱**（DelaGothicOne-Regular.ttf） | https://fonts.google.com/specimen/Dela+Gothic+One | SIL OFL 1.1（OFL_DelaGothicOne.txt） |
| 丸い太字の見出し | Otomanopee One | **同梱**（OtomanopeeOne-Regular.ttf） | https://fonts.google.com/specimen/Otomanopee+One | SIL OFL 1.1（OFL_OtomanopeeOne.txt） |
| 角ばった和文の見出し | マキナス 4 Flat | なし（再配布できない、または条件を確かめていない） | https://moji-waku.com/makinas/ （配布元から入手してこのフォルダーへ置く） | 配布元・OS の使用許諾 |
| 和文のゴシック（本文） | Noto Sans JP（可変） | **同梱**（NotoSansJP-VF.ttf） | https://fonts.google.com/noto/specimen/Noto+Sans+JP | SIL OFL 1.1（OFL_NotoSansJP.txt） |

- 同梱していない書体が無い環境では、ブラウザーが別の書体で代える。そのときは見本と字形が変わり、`examples/` の reference とは一致しない。
- 同梱していない書体のファイルを持っているなら、このフォルダーに同じファイル名で置けば使われる。
