// 書き出す盤面を選ぶ。data-fit="幅px" の要素は、はみ出さないよう文字を縮める。
const rnd=(s)=>()=>(s=(s*16807)%2147483647)/2147483647;
function scatter(parent,n,seed,make){const r=rnd(seed);for(let i=0;i<n;i++){const e=make(r,i);if(e)parent.appendChild(e)}}
function el(css,cls,text){const d=document.createElement('div');d.className=cls||'a';d.style.cssText=css;if(text!=null)d.textContent=text;return d}
window.addEventListener('DOMContentLoaded',()=>{
  const b=new URLSearchParams(location.search).get('b')||'A';
  const s=document.querySelector(`section[data-b="${b}"]`);s.classList.add('on');
  s.style.width=s.dataset.w+'px';s.style.height=s.dataset.h+'px';
  if(window.draw)window.draw(s,b);
  document.fonts.ready.then(()=>{s.querySelectorAll('[data-fit]').forEach(e=>{const m=+e.dataset.fit;let f=parseFloat(getComputedStyle(e).fontSize);let n=0;
    const size=()=>getComputedStyle(e).writingMode.startsWith('vertical')?e.scrollHeight:e.scrollWidth;
    while(size()>m&&n++<200){f*=.97;e.style.fontSize=f+'px'}})});
});
