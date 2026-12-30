/* 밝은 화면·어두운 화면 전환. 고른 값은 이 브라우저에 저장, 처음에는 컴퓨터 설정을 따름 */
{
const R=document.documentElement,K='mbc-theme',M=matchMedia('(prefers-color-scheme:dark)');
const saved=()=>{try{return localStorage.getItem(K)}catch{return null}};
const now=()=>saved()||(M.matches?'dark':'light');
const set=v=>{R.dataset.theme=v;const b=document.getElementById('theme');if(b){const t=v==='dark'?'밝은 화면으로 바꾸기':'어두운 화면으로 바꾸기';b.title=t;b.setAttribute('aria-label',t)}};
set(now());
M.addEventListener('change',()=>set(now()));
addEventListener('storage',e=>{if(e.key===K)set(now())});
document.addEventListener('DOMContentLoaded',()=>{
  const b=document.createElement('button');b.id='theme';b.type='button';
  b.innerHTML='<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9" fill="none" stroke="currentColor" stroke-width="2"/><path d="M12 3a9 9 0 0 1 0 18z" fill="currentColor"/></svg>';
  b.onclick=()=>{const v=R.dataset.theme==='dark'?'light':'dark';try{localStorage.setItem(K,v)}catch{}set(v)};
  const big=document.getElementById('big'),bar=document.querySelector('.top .wrap');
  if(big)big.before(b);else if(bar)bar.append(b);else{b.className='alone';document.body.append(b)}
  set(R.dataset.theme);
});
}
