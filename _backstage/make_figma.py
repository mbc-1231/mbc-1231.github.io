import re
S='/home/claude/backstage/site/'
t=open(S+'data-terms/index.html').read()
head=t[:t.index('<main')].replace('데이터 용어 사전</title>','Figma의 쓰임</title>').replace(' aria-current=page','').replace('용어 검색','페이지 안 검색').replace('href="terms.pdf" download="03_데이터_용어_사전.pdf"','href="figma.pdf" download="06_Figma의_쓰임.pdf"')
chart=lambda title:f'''<div class="ch">{'<b class="ct">커피값, 4년 사이 1,000원 상승</b>' if title else ''}<div class="bars">{''.join(f'<span class="{"hi" if title and y==2026 else ""}"><em>{v:,}</em><i style="height:{v/5500*100:.0f}%"></i><small>{y}</small></span>' for y,v in((2022,4000),(2023,4200),(2024,4500),(2025,4800),(2026,5000)))}</div>{'<small class="src">단위: 원 / 자료: 연습용 가상 데이터</small>' if title else ''}</div>'''
lower='<span class="low"><b>커피값 5,000원 시대</b><small>동네 카페 현장</small></span><span class="from">AI 생성 이미지</span>'
def sec(i,h,k,p,body): return f'<section class="sec card" id="{i}" data-s="{h}" data-k="{k}"><h2>{h}</h2><p class="ld">{p}</p>{body}</section>'
fig=lambda x,c,cl='':f'<figure class="{cl}"><div class="fr">{x}</div><figcaption>{c}</figcaption></figure>'
A='<span class="ar" aria-hidden="true"></span>'
page='''<div class="site"><div class="sb"></div><div class="sh"><b>오늘의 경제</b><span>물가</span><span>생활</span><span>데이터</span></div><img src="img/wide.webp" alt=""><strong>커피값 5,000원 시대</strong><p></p><p></p></div>'''
wire='''<div class="site wire"><div class="sb"></div><div class="sh"><b>로고</b><span>메뉴</span><span>메뉴</span><span>메뉴</span></div><div class="ph">사진</div><strong>제목 자리</strong><p></p><p></p></div>'''
body=f'''<main id="main" class="wrap">
<style>
.hero{{padding-bottom:0}}h2{{font-size:1.55em;line-height:1.35}}.ld{{color:var(--sub);margin:6px 0 22px}}
.sec{{padding:32px;margin-bottom:22px}}figure{{margin:0}}figure img{{display:block;width:100%}}figcaption{{margin-top:10px;font-weight:700;text-align:center;font-size:.95em}}figcaption small{{display:block;font-weight:400;color:var(--sub)}}
.flow{{display:grid;grid-template-columns:1fr 30px 1fr;gap:16px;align-items:center}}.flow.f3{{grid-template-columns:1fr 26px 1fr 26px 1fr;gap:12px}}
.ar{{justify-self:center;border:11px solid transparent;border-left:15px solid var(--main);border-right:0;margin-bottom:34px}}.pl{{justify-self:center;font-size:1.7em;font-weight:700;color:var(--main);margin-bottom:34px}}
.fr{{position:relative;aspect-ratio:16/9;border:1px solid var(--line);border-radius:8px;overflow:hidden;background:#fff;container-type:inline-size}}.fr>img{{height:100%;object-fit:cover}}
.low{{position:absolute;left:5%;bottom:9%;background:var(--main);color:#fff;padding:2cqw 3.6cqw;border-left:1.4cqw solid #fff}}.low b{{display:block;font-size:6cqw;line-height:1.3}}.low small{{font-size:3.6cqw}}.from{{position:absolute;right:3%;top:5%;background:#1c2733d9;color:#fff;font-size:3.2cqw;padding:.8cqw 2cqw}}
.ttl{{position:absolute;inset:auto 0 0;background:#1c2733d9;color:#fff;font:700 8.4cqw/1.3 Myeongjo,Batang,serif;padding:3cqw 5cqw}}
.chk{{background:repeating-conic-gradient(#e3e8eb 0 25%,#fff 0 50%) 0 0/24px 24px}}
.play{{position:absolute;inset:auto 0 0;height:1.6cqw;background:#ffffff80}}.play::before{{content:"";position:absolute;inset:0 62% 0 0;background:#fff}}
.ch{{position:absolute;inset:0;padding:4cqw 6cqw 3cqw;display:flex;flex-direction:column}}.ct{{font-size:5.2cqw;line-height:1.3;margin-bottom:1cqw}}.src{{font-size:3cqw;color:var(--sub);margin-top:1cqw}}.bars{{flex:1;display:grid;grid-template-columns:repeat(5,1fr);gap:4cqw;min-height:0}}.bars span{{display:grid;grid-template-rows:auto 1fr auto;text-align:center;min-height:0}}.bars em{{font-style:normal;font-size:3.6cqw}}.bars i{{align-self:end;background:#a9bcc5;display:block}}.bars small{{font-size:3.4cqw;color:var(--sub)}}.bars .hi i{{background:var(--main)}}.bars .hi em{{font-weight:700;color:var(--main)}}
.site{{position:absolute;inset:0;font-size:3.4cqw;display:grid;grid-template-rows:4cqw auto 1fr auto auto auto;gap:1.4cqw;padding-bottom:3cqw}}.site>*:not(.sb){{margin-inline:5cqw}}.sb{{background:#e4e9ec}}.sh{{display:flex;gap:4cqw;align-items:center}}.sh b{{margin-right:auto;color:var(--main)}}.site img,.ph{{width:90cqw;height:100%;min-height:0;object-fit:cover}}.site strong{{font:700 5cqw/1.3 Myeongjo,Batang,serif}}.site p{{height:1.2cqw;background:#dbe1e5}}.site p:last-child{{width:60%}}
.wire .ph{{border:.4cqw dashed #8fa3ad;display:grid;place-items:center;color:var(--sub);background:#f3f6f7}}.wire strong{{font-family:inherit;color:var(--sub)}}
.tip{{background:var(--soft);border-radius:8px;padding:13px 18px;margin-top:20px}}
table{{border-collapse:collapse;width:100%}}th,td{{text-align:left;padding:13px 14px;border-bottom:1px solid var(--line)}}th{{color:var(--sub);font-weight:400;font-size:.92em}}td b{{color:var(--main)}}tr.me td{{background:var(--soft)}}
.shot{{border:1px solid var(--line);border-radius:8px;overflow:hidden}}.two{{display:grid;grid-template-columns:1fr 2.1fr;gap:22px;align-items:start}}
.use{{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin:0;padding:0}}.use li{{border-top:3px solid var(--main);background:var(--bg);padding:16px}}.use b{{display:block}}.use span{{color:var(--sub);font-size:.94em}}
@media (max-width:760px){{.sec{{padding:22px 18px}}.flow,.flow.f3,.two{{grid-template-columns:1fr}}.ar{{transform:rotate(90deg);margin:0}}.pl{{margin:0;line-height:1}}.use{{grid-template-columns:1fr 1fr}}th,td{{padding:11px 8px}}}}
@media print{{.sec{{break-inside:avoid}}}}
</style>
<section class="hero" style="margin-bottom:28px"><h1>Figma의 쓰임</h1><p>화면을 설계하는 도구. 만든 그래픽은 이미지, 차트, 영상에도 활용</p></section>
'''+sec('screen','대표 쓰임: 웹과 앱 화면 설계','웹사이트 앱 디자인 ui ux 화면 html 시안','코드를 쓰기 전, 사진과 글자의 자리를 먼저 정하는 설계도',
 '<div class="flow">'+fig(wire,'자리 잡기')+A+fig(page,'완성 디자인')+'</div><p class="tip">다음 단계: <a href="../figma-web/">설계도 그림을 AI에 보여 주고 웹페이지 만들기</a></p>')+sec('image','이미지 위에 제목','썸네일 카드뉴스 글자 텍스트 png','AI 이미지 속 한글은 틀리기 쉽고 고치기 어려움. 그림은 AI로, 글자는 Figma로',
 '<div class="flow">'+fig('<img src="img/wide.webp" alt="카페에서 커피를 만드는 바리스타">','AI 이미지')+A+fig('<img src="img/wide.webp" alt=""><span class="from">AI 생성 이미지</span><span class="ttl">커피값 5,000원 시대</span>','제목을 얹은 썸네일')+'</div><p class="tip">Figma 안에서는 언제든 글자 수정 가능. PNG로 내보낸 뒤에는 글자도 그림으로 고정</p>')+sec('chart','차트 위에 제목과 출처','그래프 막대 강조 데이터 시각화','숫자는 차트 도구로, 읽는 순서는 Figma로 정리',
 '<div class="flow">'+fig(chart(0),'차트만 있는 화면')+A+fig(chart(1),'제목, 강조색, 출처를 더한 화면')+'</div><p class="tip">그림으로 넣은 차트의 숫자는 Figma에서 수정 불가. 숫자를 먼저 확인한 뒤 가져오기</p>')+sec('video','영상 위에 자막 바','캡컷 capcut 투명 png 로고 하단 자막 오버레이','Figma에서 배경이 투명한 그림을 만들고, CapCut에서 영상 위에 얹기',
 '<div class="flow f3">'+fig('<img src="img/cafe.webp" alt="카페에서 주문을 기다리는 손님"><span class="play"></span>','영상<small>CapCut</small>')+'<span class="pl">+</span>'+fig('<div class="chk" style="position:absolute;inset:0"></div>'+lower,'투명 배경 PNG<small>Figma</small>')+A+fig('<img src="img/cafe.webp" alt="">'+lower+'<span class="play"></span>','합친 화면<small>CapCut</small>')+'</div><p class="tip">투명 배경 만들기: 프레임 선택, 오른쪽 Fill(배경색) 제거, PNG로 내보내기. 체크무늬는 투명하다는 표시</p>')+sec('choose','어떤 도구를 쓸까','캔바 canva 미리캔버스 포토샵 비교 선택','하려는 일에 따라 고르는 도구',
 '<table><thead><tr><th>하려는 일</th><th>알맞은 도구</th></tr></thead><tbody><tr class="me"><td>웹과 앱 화면 설계</td><td><b>Figma</b></td></tr><tr class="me"><td>같은 모양의 자막 바, 출처를 여러 장면에 반복</td><td><b>Figma</b></td></tr><tr><td>썸네일, 카드뉴스 빠른 제작</td><td>Canva, 미리캔버스</td></tr><tr><td>사진 합성과 보정</td><td>Photoshop</td></tr><tr><td>영상 자르기, 말에 맞춘 자막</td><td>CapCut, Vrew</td></tr></tbody></table>')+sec('look','실제 화면','인터페이스 시작 새 파일 레이어 도구 패널','새 파일은 초안의 + 버튼, Design 선택',
 '<div class="two"><figure><div class="shot"><img src="img/new.webp" alt="초안 옆 더하기 버튼을 누르고 Design을 고르는 화면"></div><figcaption>새 파일 만들기</figcaption></figure><figure><div class="shot"><img src="img/screen.webp" alt="왼쪽 레이어 패널, 오른쪽 디자인 패널, 아래 툴박스가 표시된 Figma 작업 화면"></div><figcaption>왼쪽 레이어, 오른쪽 디자인, 아래 도구</figcaption></figure></div>')+sec('course','이 과정에서 쓰는 곳','수업 활용 순서','한 번 배워 네 곳에 활용',
 '<ul class="use"><li><b>이미지 제작</b><span>썸네일, 타이틀 화면</span></li><li><b>영상 편집</b><span>자막 바, 로고, 출처</span></li><li><b>웹 기초</b><span>뉴스 페이지 설계도</span></li><li><b>데이터 시각화</b><span>차트 제목과 강조</span></li></ul>')+'''</main>
<footer>AI 데이터 저널리스트 과정 수업 자료. 커피값 기사와 숫자는 연습용 가상 데이터</footer>
<script src="../lesson.js"></script></body></html>'''
open(S+'figma/index.html','w').write(head+body)
h=open(S+'index.html').read()
if 'href="figma/"' not in h:
    li=re.findall(r'<li class="card".*?</li>',h,re.S)[1]
    n=li.replace('href="tools/','href="figma/').replace('tools.pdf','figma.pdf').replace('05_도구_실습','06_Figma의_쓰임').replace('<b>도구 실습</b>','<b>Figma의 쓰임</b>')
    n=re.sub(r'<p>.*?</p>','<p>웹 화면 설계부터 이미지, 차트, 영상 위 그래픽까지</p>',n);n=re.sub(r'(<svg viewBox="0 0 24 24"[^>]*>).*?</svg>',r'\1<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 9h18M9 9v11"/></svg>',n)
    h=h.replace(li,li+n);open(S+'index.html','w').write(h)
b=open(S+'../build.py').read()
if "'figma'" not in b: open(S+'../build.py','w').write(b.replace("'tools.pdf',False)]","'tools.pdf',False),('figma','Figma의 쓰임','figma.pdf',False)]"))
