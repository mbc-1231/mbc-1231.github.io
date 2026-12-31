/* 전체 자료 검색: 모든 페이지 위쪽의 검색 버튼. 단축키 Ctrl+K */
{
const base=new URL('.',document.currentScript.src).href;
const norm=s=>s.toLowerCase().replace(/\s+/g,'');
const css=`.top #q{display:none!important}.top #q~#sitefind{margin-left:auto}#sitefind{flex:none;height:46px;padding:0 14px;display:inline-flex;align-items:center;gap:7px;border:1px solid light-dark(#e4e7ee,#263040);border-radius:10px;background:light-dark(#fff,#151b24);color:light-dark(#161a23,#e6edf3);font-size:16px;white-space:nowrap;cursor:pointer}#sitefind:hover{border-color:#2563eb}#sitefind svg{width:20px;height:20px}
#sf{text-align:left;width:min(640px,calc(100vw - 28px));max-width:none;margin:9vh auto auto;padding:18px;border:1px solid light-dark(#e4e7ee,#263040);border-radius:16px;background:light-dark(#fff,#151b24);color:light-dark(#161a23,#e6edf3);box-shadow:0 24px 64px #0006}#sf::backdrop{background:#0008}
#sf form{display:flex;gap:8px;margin:0}#sf input{flex:1;min-width:0;height:52px;padding:0 16px;font-size:18px;border:2px solid #2563eb;border-radius:10px;background:light-dark(#fff,#0d1117);color:inherit}#sf form button{height:52px;margin:0;padding:0 16px;border:1px solid light-dark(#e4e7ee,#263040);border-radius:10px;background:light-dark(#f3f5fa,#1c2533);color:inherit;font-size:16px;cursor:pointer;white-space:nowrap}
#sf div{max-height:58vh;overflow:auto;margin-top:12px}#sf div a,#sf div p{display:block;margin:0;padding:12px 14px;border-radius:10px;text-decoration:none;color:inherit;font-size:16px;line-height:1.5}#sf div a:hover,#sf div a:focus{background:light-dark(#eef2fb,#1c2533);outline-offset:-3px}#sf a b{display:block}#sf a span,#sf div p{color:light-dark(#5c6577,#a7b1c5);font-size:15px}
@media (max-width:600px){#sitefind{width:46px;padding:0;justify-content:center}#sitefind span{display:none}}@media print{#sitefind,#sf{display:none!important}}`;
let load;const pages=()=>typeof PAGES!=='undefined'?Promise.resolve():load||=new Promise((ok,no)=>{const s=document.createElement('script');s.src=base+'search.js';s.onload=ok;s.onerror=()=>{load=null;no()};document.head.append(s)});
document.addEventListener('DOMContentLoaded',()=>{
  const st=document.createElement('style');st.textContent=css;document.head.append(st);
  const b=document.createElement('button');b.id='sitefind';b.type='button';b.setAttribute('aria-label','전체 자료 검색');b.title='전체 자료 검색 (Ctrl+K)';
  b.innerHTML='<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5 21 21"/></svg><span>검색</span>';
  const d=document.createElement('dialog');d.id='sf';d.setAttribute('aria-label','전체 자료 검색');
  d.innerHTML='<form><input type="search" placeholder="예: 출석, 속보, 압축" aria-label="검색어" autocomplete="off"><button type="button">닫기</button></form><div aria-live="polite"></div>';
  document.body.append(d);
  const bar=document.querySelector('.top .wrap'),t=document.getElementById('theme')||document.getElementById('big');
  if(t&&bar?.contains(t))t.before(b);else if(bar)bar.append(b);else return;
  const q=d.querySelector('input'),out=d.querySelector('div');
  const msg=s=>{const p=document.createElement('p');p.textContent=s;out.replaceChildren(p)};
  const show=async()=>{
    const w=q.value.trim().split(/\s+/).map(norm).filter(Boolean);
    if(!w.length)return msg('찾을 단어 입력. 모든 수업 자료에서 검색');
    try{await pages()}catch{return msg('검색 목록을 불러오지 못함. 인터넷 연결 확인')}
    const r=PAGES.map(o=>{const a=norm(o.lesson+o.title),k=norm(o.keys||''),c=norm(o.text);return{o,n:w.every(x=>(a+k+c).includes(x))?w.reduce((s,x)=>s+(a.includes(x)?4:0)+(k.includes(x)?2:0)+(c.includes(x)?1:0),0):0}}).filter(x=>x.n).sort((a,b)=>b.n-a.n);
    if(!r.length)return msg('결과 없음. 더 짧은 단어로 검색');
    out.replaceChildren(...r.slice(0,20).map(({o})=>{const a=document.createElement('a'),h=document.createElement('b'),s=document.createElement('span');a.href=base+o.url;h.textContent=o.title;const i=Math.max(0,o.text.toLowerCase().indexOf(w[0])-15);s.textContent=o.lesson+': '+(i?'…':'')+o.text.slice(i,i+70)+(o.text.length>i+70?'…':'');a.append(h,s);a.onclick=()=>d.close();return a}));out.scrollTop=0};
  const open=()=>{if(!d.open){d.showModal();q.select();show();pages().catch(()=>{})}};
  b.onclick=open;q.oninput=show;d.querySelector('button').onclick=()=>d.close();d.onclick=e=>{if(e.target===d)d.close()};
  d.querySelector('form').onsubmit=e=>{e.preventDefault();out.querySelector('a')?.click()};
  addEventListener('keydown',e=>{if((e.ctrlKey||e.metaKey)&&e.key.toLowerCase()==='k'){e.preventDefault();open()}});
});
}
