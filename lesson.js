/* 수업 페이지 공통 기능: 페이지 안 검색, 큰 글씨, 사진 크게 보기 */
{
const $=i=>document.getElementById(i);
const norm=s=>s.toLowerCase().replace(/\s+/g,'');
const idx=[...document.querySelectorAll('[data-s]')].map(e=>{
  const c=e.cloneNode(true);c.querySelectorAll('style,[data-s]').forEach(x=>x.remove());
  const text=c.textContent.replace(/\s+/g,' ').trim();
  return{id:e.id,t:e.dataset.s,text,ti:norm(e.dataset.s),k:norm(e.dataset.k),b:norm(text)}});
const q=$('q'),hits=$('hits');
const find=()=>{
  const w=q.value.trim().split(/\s+/).map(norm).filter(Boolean);
  hits.replaceChildren();hits.hidden=!w.length;if(!w.length)return;
  const r=idx.map(o=>({o,n:w.every(x=>(o.ti+o.k+o.b).includes(x))?w.reduce((a,x)=>a+(o.ti.includes(x)?4:0)+(o.k.includes(x)?2:0)+(o.b.includes(x)?1:0),0):0})).filter(x=>x.n).sort((a,b)=>b.n-a.n);
  if(!r.length){const p=document.createElement('p');p.textContent='결과 없음. 더 짧은 단어로 검색';hits.append(p);return}
  r.slice(0,6).forEach(({o})=>{const a=document.createElement('a');a.href='#'+o.id;a.textContent=o.t;a.onclick=()=>{hits.hidden=true};hits.append(a)})};
q.addEventListener('input',find);q.addEventListener('focus',find);
q.addEventListener('keydown',e=>{if(e.key==='Enter')hits.querySelector('a')?.click();if(e.key==='Escape')hits.hidden=true});
document.addEventListener('click',e=>{if(!e.target.closest('.top'))hits.hidden=true});
const get=()=>{try{return localStorage.getItem('ot-big')==='1'}catch{return false}};
const big=v=>{document.documentElement.classList.toggle('big',v);$('big').setAttribute('aria-pressed',v);$('big').textContent=v?'보통 글씨':'큰 글씨'};
big(get());$('big').onclick=()=>{const v=!document.documentElement.classList.contains('big');big(v);try{localStorage.setItem('ot-big',v?'1':'0')}catch{}};
}
