/* 인쇄·PDF 저장: 접힌 내용과 탭을 펼친 복사본을 인쇄하고, 끝나면 원래 화면으로 복귀 */
{
let live=null,copy=null,y=0;
/* A4와 비율이 같은 큰 종이로 잡아 컴퓨터 화면 배치 그대로 저장 */
const page=document.createElement('style');page.textContent='@page{size:297mm 420mm;margin:8mm 0}@media print{section{padding-block:22px!important}}';
addEventListener('beforeprint',()=>{
  if(copy||document.body.classList.contains('only'))return; /* only: 실습 결과물만 저장할 때 */
  live=document.querySelector('main');if(!live||!window.printAll)return;
  y=scrollY;copy=live.cloneNode(true);
  const a=live.querySelectorAll('select'),b=copy.querySelectorAll('select');a.forEach((s,i)=>b[i].value=s.value);
  live.replaceWith(copy);document.head.append(page);window.printAll()});
addEventListener('afterprint',()=>{if(!copy)return;copy.replaceWith(live);copy=null;page.remove();scrollTo({top:y,behavior:'instant'})});
const btn=document.getElementById('save');if(btn){btn.style.cssText='background:#2563eb;color:#fff;border-color:#2563eb;font-weight:700';btn.onclick=()=>window.print()}
}
