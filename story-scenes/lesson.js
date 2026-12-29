/* 공통 기능: 페이지 안 검색, 큰 글씨 */
{
const $=i=>document.getElementById(i),norm=s=>s.toLowerCase().replace(/\s+/g,'');
const idx=[...document.querySelectorAll('[data-s]')].map(e=>{const c=e.cloneNode(true);c.querySelectorAll('style').forEach(x=>x.remove());
  return{id:e.id,t:e.dataset.s,all:norm(e.dataset.s+(e.dataset.k||'')+c.textContent),ti:norm(e.dataset.s+(e.dataset.k||''))}});
const q=$('q'),hits=$('hits');
const find=()=>{const w=q.value.trim().split(/\s+/).map(norm).filter(Boolean);hits.replaceChildren();hits.hidden=!w.length;if(!w.length)return;
  const r=idx.filter(o=>w.every(x=>o.all.includes(x))).sort((a,b)=>w.filter(x=>b.ti.includes(x)).length-w.filter(x=>a.ti.includes(x)).length);
  if(!r.length){const p=document.createElement('p');p.textContent='결과 없음. 더 짧은 단어로 검색';hits.append(p)}
  r.slice(0,6).forEach(o=>{const a=document.createElement('a');a.href='#'+o.id;a.textContent=o.t;a.onclick=()=>{hits.hidden=true};hits.append(a)})};
q.oninput=q.onfocus=find;
q.onkeydown=e=>{if(e.key==='Enter')hits.querySelector('a')?.click();if(e.key==='Escape')hits.hidden=true};
document.addEventListener('click',e=>{if(!e.target.closest('.top'))hits.hidden=true});
let on=false;try{on=localStorage.getItem('ot-big')==='1'}catch{}
const big=v=>{on=v;document.documentElement.classList.toggle('big',v);$('big').setAttribute('aria-pressed',v);$('big').textContent=v?'보통 글씨':'큰 글씨'};
big(on);$('big').onclick=()=>{big(!on);try{localStorage.setItem('ot-big',on?'1':'0')}catch{}};
}
