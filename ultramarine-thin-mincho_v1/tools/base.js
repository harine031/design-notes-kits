// 見本の HTML の共通。?b=キー の盤面だけを出す。盤面の大きさは data-w / data-h。
// fit(el)：欧文の題などを、字形は変えずに大きさだけで data-fit の幅へ合わせる。
(async () => {
  const key = new URLSearchParams(location.search).get('b');
  for (const s of document.querySelectorAll('.bd')) {
    s.style.width = s.dataset.w + 'px'; s.style.height = s.dataset.h + 'px';
    if (!key || s.dataset.b === key) s.classList.add('on');
  }
  await document.fonts.ready;
  for (const e of document.querySelectorAll('[data-fit]')) {
    const want = +e.dataset.fit;
    e.style.whiteSpace = 'nowrap'; e.style.display = 'inline-block';
    let fs = 100; e.style.fontSize = fs + 'px';
    for (let i = 0; i < 4; i++) { fs *= want / e.getBoundingClientRect().width; e.style.fontSize = fs + 'px'; }
  }
  if (window.after) await window.after();
  document.title = 'ready';
})();
