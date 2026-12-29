"""도구 실습 페이지 만들기: site/tools/index.html. 내용은 아래 LS만 고치고 다시 실행"""
import os,re,html
from PIL import Image
B=os.path.dirname(os.path.abspath(__file__))
def im(n): return Image.open(f'{B}/site/tools/img/{n}.webp').size
def fig(n,cap,alt=''):
    w,h=im(n);return f'<figure><button aria-label="{cap} 크게 보기"><img src="img/{n}.webp" width="{w}" height="{h}" loading="lazy" alt="{alt or cap}"></button><figcaption>{cap}</figcaption></figure>'
F=lambda n,cap:fig(n,cap)
ROW=lambda *a:'<div class="row">'+''.join(fig(*x) for x in a)+'</div>'
M=lambda t:f'<p class="memo"><b>참고</b>{t}</p>'
DO=lambda *a:'<ul class="do">'+''.join(f'<li><span>{x}</span></li>' for x in a)+'</ul>'
TB=lambda head,*r:'<table class="tb"><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in head)+'</tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in x)+'</tr>' for x in r)+'</tbody></table>'
ASK=lambda t:f'<div class="ask"><p>{t}</p><button data-copy>문장 복사</button></div>'
CK=lambda *a:'<div class="ck">'+''.join(f'<label><input type="checkbox"><span>{x}</span></label>' for x in a)+'</div>'
SL=lambda cls,*a:f'<div class="sl {cls}">'+''.join(f'<div><b>{x}</b>{y}</div>' for x,y in a)+'</div>'
K=lambda s:' '.join(f'<kbd>{x}</kbd>' for x in s.split('+'))
A=lambda u,t:f'<a href="https://{u}" target="_blank" rel="noopener">{t}</a>'
A1=('#234b63','#eaf0f2','#b9cad2')
LS=[
('notion','Notion 첫날','가입부터 내 페이지 게시까지',A1,'n-join','먼저 준비',['준비물: Google 계정','결과물: 내 실습 페이지 링크'],[
 ('가입하기',F('n-join','Google 계정으로 계속하기')+DO(f'주소: {A("www.notion.com/ko","notion.com")}','수업용 Google 계정 권장','학교 메일은 졸업 후 막힐 수 있음. 비밀번호 로그인도 함께 설정')),
 ('메뉴 위치 익히기',ROW(('n-set','왼쪽 아래: 설정'),('n-more','오른쪽 위 점 세 개: 복제, 전체 너비, 내보내기'))+F('n-toc','페이지 사용자 지정에서 목차 켜기')),
 ('빈 줄에서 / 누르기',F('n-slash','/ 하나로 열리는 블록 메뉴')+TB(('입력','결과','쓰임'),('/페','페이지','페이지 안에 새 페이지'),('/콜','콜아웃','눈에 띄는 안내 상자'),('/토','토글','접었다 펼치는 목록'),('/목','목차','제목을 모은 자동 목차'),('/표','표','간단한 표'),('/코','코드','코드를 담는 상자'))+M('첫 글자만 써도 찾아 줌')),
 ('빠른 입력과 단축키',TB(('줄 맨 앞에 쓰고 스페이스','결과'),(K('#')+' '+K('##')+' '+K('###'),'제목 1, 2, 3'),(K('-'),'점 목록'),(K('1.'),'번호 목록'),(K('[]'),'할 일 체크'),(K('>'),'토글'),(K('---'),'구분선. 스페이스 없이 바로 생김'))+TB(('단축키','기능'),(K('Ctrl+B'),'굵게'),(K('Ctrl+K'),'링크 넣기'),(K('Ctrl+D'),'블록 복제'),(K('Ctrl+P'),'페이지 찾기'),(K('Shift+Enter'),'블록 안에서 줄 바꾸기'),(K('Ctrl+Z'),'되돌리기'))+M('Mac은 Ctrl 대신 Cmd')),
 ('아이콘과 이모지로 꾸미기',F('n-icon','제목 위에 마우스를 올리면 아이콘 추가, 커버 추가')+F('n-emoji',': 뒤에 이름을 쓰면 이모지 검색')),
 ('실습: 내 페이지 만들기',DO(f'따라 만들 견본: {A("k-fruits.notion.site/sample","샘플 페이지 열기")}')+CK('# 으로 요일 제목 달기','/이미지로 사진 넣기','Ctrl + K 로 링크 걸기','블록을 옆으로 끌어 2단 만들기','/콜 로 안내 상자 만들기','아이콘과 커버 꾸미기')),
 ('공유하고 게시하기',F('n-pub','공유 버튼, 게시 탭에서 웹 주소 만들기')+F('n-pubbar','게시 중이면 화면 위에 나타나는 줄')+TB(('구분','누가 보나'),('공유','초대한 Notion 계정만'),('게시','링크를 아는 사람 누구나, 로그인 없이'))+F('n-dup','템플릿 복제를 켜면 방문자에게 보이는 복제 버튼')),
 ('파일로 내보내기',F('n-exp','PDF, HTML, Markdown 중 선택')+M('모양이 조금 바뀔 수 있음. 링크 공유가 가장 깔끔')),
 ('오늘 제출',CK('내 실습 페이지 게시 링크','설문지','상담 일정')),
]),
('flow','Flow 영상 제작','스크립트에서 20초 세로 영상까지',A1,'f-vid','영상 만들기',['준비물: Google 계정, AI 크레딧','결과물: mp4 영상 1개'],[
 ('스크립트 먼저 쓰기',SL('',('0~5초','문제<br>영수증 더미 앞 한숨<br>"영수증 30장, 누가 정리하죠?"'),('5~8초','보조 화면<br>영수증 가까이<br>음악만'),('8~15초','사용 장면<br>휴대폰 촬영, 표로 정리<br>"사진 한 장이면 자동 정리"'),('15~20초','결과<br>웃으며 노트북 닫기<br>"지출 정리 끝"'))+M('불편함, AI 쓰는 장면, 달라진 결과 순서')),
 ('새 프로젝트 열기',DO(f'{A("flow.google.com","flow.google.com")} 접속, 로그인, 새 프로젝트')+F('f-home','왼쪽 메뉴, 가운데 작업물, 오른쪽 AI 에이전트')+F('f-new','위쪽 + 버튼: 업로드, 캐릭터, 새로운 장면')),
 ('세로 9:16 설정',ROW(('f-set1','생성 전 확인: 항상'),('f-set2','동영상 비율 9:16'),('f-set3','이미지 9:16, 출력 x1'))+M('출력 x1 이면 크레딧 절약')),
 ('에이전트에게 부탁하기',F('f-ask','스크립트를 그대로 붙여 넣기')+ASK('[서비스명]을 소개하는 20초 세로(9:16) 쇼츠. 구성: ① 0~5초 문제: [화면], 내레이션 "…" ② 5~15초 사용 장면: [화면], 내레이션 "…" ③ 15~20초 결과: [화면], 내레이션 "…". 중간에 [사물] 클로즈업 B-roll, 밝은 배경음악과 한국어 내레이션. 먼저 장면별 이미지를 만들고, 그 이미지로 영상을 만든 뒤, 하나의 장면으로 연결.'.replace('①','1)').replace('②','2)').replace('③','3)'))),
 ('이미지 보고, 영상 승인',F('f-ok','이미지 4장 확인. 크레딧 안내가 뜨면 승인')+F('f-vid','재생 표시가 있는 것이 완성된 영상')+ASK('2번 영상 다시, 휴대폰 화면을 더 크게')),
 ('장면 이어 붙이기',F('f-add','새로운 장면, + 버튼, 클립 고르고 미디어 추가')+F('f-ext','클립 끝 + 버튼: 다음 장면은 클립 추가, 이어 만들기는 연장')+F('f-line','문제, 보조 화면, 사용 장면, 결과 순서로 20초')),
 ('영상 내려받기',F('f-down','제목 쓰고 오른쪽 위 내려받기 버튼')),
 ('마지막 확인',CK('세로 9:16, 10~25초','첫 3초 안에 문제 제시','이어폰으로 목소리와 음악 확인','마지막 장면에 서비스 이름')),
]),
('youtube','YouTube 쇼츠 올리기','일부 공개로 올리고 링크 제출',A1,'y-info','영상 만들기',['준비물: 세로 영상, 3분 이하','결과물: 영상 링크'],[
 ('업로드 시작',F('y-new','오른쪽 위 만들기, 동영상 업로드')+F('y-file','파일 선택 또는 끌어다 놓기')+M('처음이면 채널 만들기 화면이 먼저 나옴')),
 ('제목과 설명 쓰기',F('y-info','제목은 한 문장, 끝에 #shorts')+DO('설명 칸: 수업 이름, 사용한 도구, AI로 만든 영상 표기')),
 ('시청자와 AI 표시',F('y-kid','아니요, 아동용이 아닙니다')+F('y-ai','자세히 보기에서 AI 사용: 예')+M('진짜처럼 보이는 AI 인물과 장면은 꼭 표시')),
 ('검토하고 공개 범위 고르기',F('y-check','발견된 문제가 없으면 다음')+F('y-open','일부 공개 선택 후 저장')+TB(('공개 상태','누가 보나','쓰는 때'),('비공개','나와 초대한 사람','연습'),('일부 공개','링크를 아는 사람','수업 제출'),('공개','누구나','홍보, 포트폴리오'))),
 ('링크 복사해서 제출',F('y-link','링크 칸 오른쪽 복사 버튼')+F('y-list','콘텐츠, Shorts 탭에서 일부 공개 확인')),
 ('마지막 확인',CK('Shorts 탭에 표시','AI 사용: 예','공개 상태: 일부 공개','시크릿 창에서 링크 재생')),
]),
('case','AI 활용 사례 조사','실제 기업 사례에서 우리 팀 서비스로',A1,'c-ex2','발표 준비',['팀 활동','결과물: 발표자료, 쇼츠 1편'],[
 ('사례 하나 고르기',SL('n5',('소개','기업 이름, 쓰는 사람'),('문제','원래 겪던 불편'),('AI의 역할','넣는 것, 나오는 것'),('돈 버는 방법','고객이 돈을 내는 이유'),('우리 아이디어','다른 곳에 써 보기'))+DO('찾아볼 말: AI 불량 검사, AI 영수증 인식, AI 운동 자세 분석, AI 음성 더빙, AI 재고 예측')),
 ('조사하고 발표하기',SL('n3',('1. 모으기','공식 홈페이지, 기사 2개 이상'),('2. 만들기','6장 이내, 장마다 출처'),('3. 발표','팀별 5분'))+M('숫자와 사실은 원문과 한 번 더 비교')),
 ('발표자료 예시',ROW(('c-ex1','AI 자율주행 트럭'),('c-ex2','AI 스마트 양봉 로봇'))+M('예시는 분량이 많은 편. 이번 과제는 6장 이내')),
 ('우리 팀 서비스로 바꾸기',SL('',('가져온 기능','사례에서 하나만'),('사용자와 문제','누가 무엇이 불편한지'),('사용 흐름','입력, AI 처리, 결과'),('첫 고객','누가 왜 먼저 쓸지'))+DO('발표자료 1개와 30초 안팎 세로 영상 1편')),
 ('발표자료 도구 고르기',TB(('도구','좋은 점','아쉬운 점'),('Gamma','주제만 넣어도 디자인까지 완성','무료 크레딧 제한'),('ChatGPT','대화로 내용과 구성 다듬기','기본 디자인이 단순'),('Gemini','구글 슬라이드에서 팀 작업','한 장씩 만드는 방식'),('Claude','자료 읽고 흐름 잡기','디자인은 Gamma보다 수수함'))+M('Notebook으로 정리, AI로 6장 구성, Gamma로 완성')),
 ('마지막 확인',CK('누가, 언제, 무엇을 해결하는지 친구가 설명 가능','발표 다섯 항목 모두 포함','장마다 출처 표시')),
]),
('notebook','Gemini Notebook','자료를 넣고 질문하는 AI 노트',A1,'b-map','발표 준비',['옛 이름: NotebookLM','결과물: 정리된 사례 자료'],[
 ('찾아서 들어가기',F('b-find','노트북lm 검색, Gemini Notebook 선택')+F('b-new','오른쪽 새 노트북 버튼')),
 ('화면 세 칸',F('b-main','왼쪽 출처, 가운데 채팅, 오른쪽 스튜디오')),
 ('자료 넣기',ROW(('b-file','파일: 끌어다 놓기'),('b-url','웹사이트: 주소 붙여 넣고 삽입'))+F('b-web','주소를 모르면 검색어로 찾고 가져오기')+F('b-sum','자료가 들어가면 가운데에 자동 요약')),
 ('스튜디오로 바꿔 보기',F('b-map','버튼 하나로 만든 마인드맵')+DO('오디오, 슬라이드, 동영상, 보고서, 퀴즈, 인포그래픽도 가능')),
 ('Gemini에게 6장 구성 부탁',F('b-gem','장마다 제목과 핵심 문장')+ASK("AI 영수증 인식 기능을 응용한 '동아리 지출 정리 AI' 서비스 발표자료 6장 구성안을 만들어줘. 슬라이드별 제목과 핵심 문장 하나씩.")),
]),
('gamma','Gamma로 발표자료','한 문장 부탁으로 6장 완성',A1,'g-done','발표 준비',['준비물: Google 계정, 정리한 사례','결과물: 발표자료 6장'],[
 ('로그인',F('g-login','Google로 계속하기')+DO(f'주소: {A("gamma.app","gamma.app")}')),
 ('첫 화면',F('g-home','가운데 입력창, 아래 형식, 오른쪽 위 남은 크레딧')),
 ('프레젠테이션 고르고 부탁하기',F('g-ask','형식을 고른 뒤 문장 붙여 넣기')+ASK('AI 실제 활용 사례 분석 발표: [기업명]의 [AI 서비스명]. 6장 구성: 1) 서비스 소개(기업명, 사용자) 2) 해결하는 문제 3) AI의 역할(입력, AI 판단, 결과) 4) 사업화 방식(실제 활용처, 고객이 비용을 내는 이유) 5) 우리 팀의 아이디어 6) 정리와 출처. 비전공자 발표용, 슬라이드마다 핵심 문장 1개와 짧은 근거.')),
 ('개요 고치고 생성',F('g-plan','문장을 눌러 바로 수정. 다 고친 뒤 생성')+F('g-make','한 장씩 만들어지는 화면')+M('크레딧 절약: 개요에서 충분히 고치고 생성은 한 번')),
 ('우리 팀 아이디어로 바꾸기',F('g-done','왼쪽 목록에서 6장 확인. 발표 버튼으로 전체 화면')+F('g-idea','5번은 AI가 쓴 임시 내용. 팀 생각으로 교체')),
 ('말로 고치기',ROW(('g-fix','Agent에 부탁'),('g-cmp','원본과 수정본 중 선택'))+ASK('1번 슬라이드 이미지를 실제 사진 느낌으로 바꿔줘')+F('g-style','스타일: 글꼴, 색, 이미지 한 번에 변경')),
 ('내보내기',F('g-exp','PDF 또는 PowerPoint')+M('PowerPoint는 모양이 조금 바뀔 수 있음')),
 ('마지막 확인',CK('6장 이내, 다섯 항목 포함','장마다 출처, 숫자는 원문 확인','우리 팀 아이디어는 직접 작성','팀원 모두 편집 가능')),
]),
]
src=open(B+'/site/data-terms/index.html').read();svg=re.search(r'<a class="logo".*?(<svg.*?</svg>)',src,re.S)[1]
sty=lambda c:f'--c:{c[0]};--b:{c[1]};--m:{c[2]}'
def card(l): return f'<li style="{sty(l[3])}"><a href="#{l[0]}"><span class="im"><img src="img/{l[4]}.webp" alt=""></span><span class="tx"><b>{l[1]}</b><small>{l[2]}</small><i>{len(l[7])}단계</i></span></a></li>'
secs='<div class="duo">'
for g,sub in (('먼저 준비','1주차'),('영상 만들기','이미지, 영상'),('발표 준비','AI 활용 사례')):
    secs+=f'<section class="sec"><h2>{g}<span>{sub}</span></h2><ul class="cards">'+''.join(card(l) for l in LS if l[5]==g)+'</ul></section>'+('</div>' if g=='영상 만들기' else '')
more=''.join(f'<li><a href="../{u}/"><span class="tx"><b>{t}</b><small>{d}</small></span></a></li>' for u,t,d in(('units','수업 조각','80일 흐름을 따라 골라 보는 화면'),('data-terms','데이터 용어 사전','용어 하나에 그림 하나'),('data','데이터 기초','표에서 데이터베이스까지')))
def les(i,l):
    ids=[f'{l[0]}-{n+1}' for n in range(len(l[7]))]
    st=''.join(f'<section class="st" id="{ids[n]}" data-s="{html.escape(t)}" data-k="{l[1]}"><h3><b>{n+1}</b>{t}</h3>{h}</section>' for n,(t,h) in enumerate(l[7]))
    p=f'<a href="#{LS[i-1][0]}">이전: {LS[i-1][1]}</a>' if i else ''
    x=f'<a href="#{LS[i+1][0]}">다음: {LS[i+1][1]}</a>' if i<len(LS)-1 else '<a href="#">전체 보기</a>'
    return f'<article class="ls" id="{l[0]}" style="{sty(l[3])}"><div class="lh"><div><h2 tabindex="-1">{l[1]}</h2><p class="lead">{l[2]}</p><ul class="pill">'+''.join(f'<li>{q}</li>' for q in l[6])+f'<li style="padding:0;background:none"><button data-pdf>이 수업 PDF</button></li></ul></div></div><div class="lay"><ol class="toc" aria-label="단계">'+''.join(f'<li><a href="#{a}">{t}</a></li>' for a,(t,_) in zip(ids,l[7]))+f'</ol><div>{st}<nav class="nx" aria-label="다른 수업">{p}{x}</nav><p class="std">화면 기준일 2026.12.10. 도구 화면과 무료 사용량은 바뀔 수 있음</p></div></div></article>'
JS='''
{const $$=s=>[...document.querySelectorAll(s)],home=document.getElementById('home'),dl=document.querySelector('dialog');
const title=document.title;let first=true;
const show=()=>{const k=decodeURIComponent(location.hash.slice(1)),t=k&&document.getElementById(k),l=t&&t.closest('.ls');$$('.ls').forEach(x=>x.classList.toggle('on',x===l));home.hidden=!!l;document.title=l?l.querySelector('h2').textContent+' | '+title:title;
if(l){const go=()=>t===l?scrollTo({top:0,behavior:'instant'}):t.scrollIntoView({behavior:'instant'});go();if(t===l&&!first)l.querySelector('h2').focus({preventScroll:true});
$$('.ls.on img').forEach(i=>i.loading='eager');if(t!==l)Promise.all($$('.ls.on img').map(i=>i.decode().catch(()=>{}))).then(go)}else if(!first)scrollTo({top:0,behavior:'instant'});first=false;spy()};
const spy=()=>{const l=document.querySelector('.ls.on');if(!l)return;const s=[...l.querySelectorAll('.st')];let n=0;s.forEach((x,i)=>{if(x.getBoundingClientRect().top<200)n=i});if(innerHeight+scrollY>document.documentElement.scrollHeight-60)n=Math.max(n,s.length-1);l.querySelectorAll('.toc a').forEach((a,i)=>a.classList.toggle('now',i===n))};
addEventListener('scroll',spy,{passive:true});addEventListener('hashchange',show);
document.addEventListener('click',async e=>{const b=e.target.closest('button');if(!b)return;
if(b.closest('figure')){const i=b.querySelector('img');dl.querySelector('img').src=i.src;dl.querySelector('img').alt=i.alt;dl.showModal()}
else if(b.closest('dialog'))dl.close();
else if('copy'in b.dataset){try{await navigator.clipboard.writeText(b.previousElementSibling.textContent);b.textContent='복사 완료'}catch{b.textContent='복사 실패. 직접 선택'}setTimeout(()=>b.textContent='문장 복사',1800)}
else if('pdf'in b.dataset){document.body.classList.add('one');await Promise.all($$('.ls.on img').map(i=>i.decode().catch(()=>{})));print();document.body.classList.remove('one')}});
dl.addEventListener('click',e=>{if(e.target===dl)dl.close()});
$$('.ck input').forEach((c,i)=>{const k='tool-ck-'+c.closest('.st').id+'-'+[...c.closest('.ck').children].indexOf(c.parentNode);try{c.checked=localStorage.getItem(k)==='1'}catch{}c.onchange=()=>{try{localStorage.setItem(k,c.checked?'1':'0')}catch{}}});
window.printAll=()=>$$('img').forEach(i=>i.loading='eager');show()}
'''
out=f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<title>도구 실습</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="../round.css">
</head><body>
<header class="top"><div class="wrap"><a class="logo" href="../">{svg}<span>수업 자료</span></a><nav aria-label="수업"><a href="../ot/">오리엔테이션</a><a href="#" aria-current="page">도구 실습</a><a href="../units/">수업 조각</a><a href="../data/">데이터 기초</a><a href="../data-terms/">용어 사전</a></nav><input id="q" type="search" placeholder="단계 검색" aria-label="단계 검색" autocomplete="off"><button id="big" class="s" aria-pressed="false">큰 글씨</button><a class="s pdf" href="tools.pdf" download="05_도구_실습.pdf">PDF</a><div id="hits" hidden></div></div></header>
<main class="wrap" id="main"><div id="home"><section class="hero"><div><h1>도구 실습 안내</h1><p class="lead">과정에서 쓰는 도구 여섯 가지. 실제 화면 순서대로 정리한 실습 자료</p></div></section>{secs}<section class="sec"><h2>함께 보는 자료</h2><ul class="cards sm">{more}</ul></section></div>
<div id="first">{''.join(les(i,l) for i,l in enumerate(LS))}</div></main>
<footer>AI 데이터 저널리스트 과정 수업 자료</footer>
<dialog aria-label="화면 크게 보기"><img src="data:," alt=""><button>닫기</button></dialog>
<script>{JS}</script>
<script src="../lesson.js"></script>
</body></html>'''
open(B+'/site/tools/index.html','w').write(out);print('수업',len(LS),'단계',sum(len(l[7]) for l in LS),'화면',len(set(re.findall(r'img/([\w-]+)\.webp',out))))
