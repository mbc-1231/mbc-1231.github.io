# 그림으로 요청하는 웹페이지 실습: python3 make_figma_web.py (Figma 화면은 capture/figma_web.py)
import os,re
from io import BytesIO
from PIL import Image
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));S=H+'/site/';D=S+'figma-web/'
def wire(n=4,px=0):  # 설계도: 실제 크기 1200x760을 그대로 축소
    r=lambda x,y,w,h,f,s='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {s}/>'
    t=lambda x,y,z,s,a='start',w=400,c='#1c2733':f'<text x="{x}" y="{y}" font-size="{z}" text-anchor="{a}" font-weight="{w}" fill="{c}">{s}</text>'
    o=r(0,0,1200,760,'#fff')
    if n>1:o+=r(0,0,1200,80,'#eef2f4')+r(40,120,540,360,'#c5d0d6')+r(40,520,360,200,'#e0e7ea')
    if n>2:o+=t(40,50,24,'오늘의 경제',w=700)+t(1160,49,20,'물가　생활　데이터','end')+t(310,310,28,'사진','middle')+t(620,275,50,'커피값 5,000원 시대',w=700)+t(620,330,24,'4년 사이 1,000원 상승',c='#56616b')+t(66,570,26,'얼마나 올랐나',w=700)
    if n>3:o+=r(420,520,360,200,'#e0e7ea')+r(800,520,360,200,'#e0e7ea')+t(446,570,26,'왜 올랐나',w=700)+t(826,570,26,'손님의 선택',w=700)
    return f'<svg viewBox="0 0 1200 760" {"width=1200 height=760" if px else ""} role="img" aria-label="뉴스 페이지 설계도" font-family="Malgun Gothic,맑은 고딕,Noto Sans CJK KR,sans-serif">{o}</svg>'
sketch='''<svg viewBox="0 0 1200 760" role="img" aria-label="종이에 손으로 그린 배치" font-family="Malgun Gothic,맑은 고딕,Noto Sans CJK KR,sans-serif"><defs><filter id="w" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".012" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="16"/></filter></defs><rect width="1200" height="760" fill="#fbfaf6"/><g filter="url(#w)" fill="none" stroke="#3c4650" stroke-width="5" stroke-linecap="round"><path d="M40 85H1160M50 130H575V480H48ZM50 130L575 480M575 130L48 480M625 235H1130M625 285H1060M625 350H980M42 525H398V720H40ZM422 522H778V722H420ZM802 525H1160V720H800Z"/></g><g fill="#3c4650" font-size="34" filter="url(#w)"><text x="46" y="60">신문 이름</text><text x="1010" y="60">메뉴</text><text x="625" y="205">제목 크게</text><text x="170" y="635">카드 1</text><text x="550" y="635">카드 2</text><text x="930" y="635">카드 3</text></g></svg>'''
def pair(a,b):  # 왼쪽 안 맞음, 오른쪽 맞음. 칸 하나 160x90
    return f'<svg viewBox="0 0 344 118" aria-hidden="true" font-family="Malgun Gothic,맑은 고딕,Noto Sans CJK KR,sans-serif"><svg x="0" y="0" width="160" height="90" viewBox="0 0 160 90"><rect width="160" height="90" fill="#eef2f4"/>{a}</svg><svg x="184" y="0" width="160" height="90" viewBox="0 0 160 90"><rect width="160" height="90" fill="#eef2f4"/>{b}</svg><text x="80" y="110" text-anchor="middle" font-size="13" fill="#a8481a" font-weight="700">안 맞음</text><text x="264" y="110" text-anchor="middle" font-size="13" fill="#234b63" font-weight="700">맞음</text></svg>'
_r=lambda x,y,w,h,f='#234b63',s='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {s}/>'
_t=lambda x,y,s,z=10,f='#fff':f'<text x="{x}" y="{y}" font-size="{z}" fill="{f}" font-weight="700">{s}</text>'
_d='fill-opacity="0" stroke="#7d929d" stroke-width="1.5" stroke-dasharray="4 3"'
G='#b9c7ce'
SITES=[('mbc','MBC 뉴스 첫 화면','https://imnews.imbc.com/','나란한 뉴스 4개의 가로와 간격이 모두 같음'),
('yt','MBC뉴스 유튜브','https://www.youtube.com/@MBCNEWS11/videos','썸네일 크기가 같고, 로고는 오른쪽 위 같은 자리'),
('krds','정부 디자인 시스템 KRDS','https://www.krds.go.kr/html/site/style/style_05.html#anchor-page-5','카드 사이 간격을 24px로 정한 규칙'),
('ads','Google 광고 크기 안내','https://support.google.com/google-ads/answer/1722096?hl=ko','배너마다 정해진 가로와 세로. 사양에서 이미지 광고 펼치기')]
EX=[('영상 위 자막 바','1920 × 1080, 영상과 같은 크기','자막이 화면 밖으로 잘리거나 엉뚱한 자리에 놓임',
 _r(0,0,160,90,G)+_r(70,72,120,30)+_t(78,86,'커피값 5,000원'),_r(0,0,160,90,G)+_r(10,58,100,22)+_t(18,73,'커피값 5,000원')),
('유튜브 썸네일','가로 16 : 세로 9, 권장 3840 × 2160','양옆에 빈 띠가 생기거나 제목이 잘림',
 _r(0,0,160,90,'#1c2733')+_r(35,0,90,90,G)+_t(42,80,'커피값 5,000',10,'#1c2733'),_r(0,0,160,90,G)+_t(12,78,'커피값 5,000원',14,'#1c2733')),
('광고와 배너 자리','300 × 250처럼 정해진 칸','등록이 거절되거나 그림이 찌그러짐',
 _r(38,10,84,70,'#fff',_d)+_r(20,24,124,40)+_t(56,48,'배너',12),_r(38,10,84,70)+_t(68,49,'배너',12)+_r(38,10,84,70,'#fff',_d)),
('나란히 놓는 카드','모든 카드의 가로, 세로, 간격','줄이 어긋나고 급하게 만든 느낌',
 _r(8,14,44,58,'#8ea6b2')+_r(56,22,38,44,'#8ea6b2')+_r(106,10,48,68,'#8ea6b2'),_r(8,16,44,58,'#8ea6b2')+_r(58,16,44,58,'#8ea6b2')+_r(108,16,44,58,'#8ea6b2')),
('여러 장면의 로고와 출처','장면마다 같은 X, Y 위치','장면이 바뀔 때 로고가 튀어 보임',
 _r(6,8,70,74,G)+_r(84,8,70,74,G)+_r(12,14,22,12)+_r(118,26,28,16),_r(6,8,70,74,G)+_r(84,8,70,74,G)+_r(12,14,22,12)+_r(90,14,22,12)),
('인쇄하는 안내문','A4 용지 210 × 297 mm','가장자리 글자가 잘리거나 여백이 한쪽으로 쏠림',
 _r(52,4,58,82,'#fff','stroke="#7d929d"')+_r(66,14,44,6)+_r(66,28,44,4,G)+_r(66,38,44,4,G)+_r(66,48,44,4,G),_r(52,4,58,82,'#fff','stroke="#7d929d"')+_r(60,14,42,6)+_r(60,28,42,4,G)+_r(60,38,42,4,G)+_r(60,48,42,4,G))]
P1='커피값이 오른 이야기를 다룬 뉴스 웹페이지 제작. HTML 파일 하나로.'
P2='''첨부한 그림의 배치와 크기 비율대로 뉴스 웹페이지 제작. HTML 파일 하나로.
- 전체 가로 1200px, 사진은 절반 너비
- 짙은 회색 네모는 사진 자리
- 그림에 적힌 글자는 그대로 사용
- 카드를 누르면 기사 내용 펼치기
- 휴대폰에서는 사진, 제목, 카드 순서로 한 줄에 하나씩 배치'''
P3=['사진과 제목의 너비를 똑같이 맞추기','카드 세 개의 높이를 같게 맞추기','휴대폰에서 제목 글자를 조금 작게 줄이기','다른 부분은 그대로 두고 메뉴 글자만 굵게 바꾸기']
if __name__=='__main__':
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'))
        def shot(url,out,w,h,act=None,full=False):
            g=b.new_page(viewport=dict(width=w,height=h),device_scale_factor=1.5 if w<500 else 1)
            g.goto('file://'+D+'example/'+url);act and act(g)
            Image.open(BytesIO(g.screenshot(full_page=full))).convert('RGB').save(D+'img/'+out,quality=88,method=6)
        shot('words.html','words.webp',1200,760);shot('design.html','design.webp',1200,760)
        shot('design.html','open.webp',1200,860,lambda g:g.click('.cards button'))
        shot('design.html','phone.webp',375,760,None,True)
        g=b.new_page(viewport=dict(width=1200,height=760));g.set_content('<style>body{margin:0}svg{display:block}</style>'+wire(4,1))
        g.screenshot(path=D+'img/plan.png')
        g.set_content('<style>body{margin:0}svg{display:block;width:1200px}</style>'+sketch);Image.open(BytesIO(g.screenshot())).convert('RGB').save(D+'img/sketch.webp',quality=90,method=6)
    head=open(S+'figma/index.html').read();head=head[:head.index('<main')].replace('Figma의 쓰임</title>','그림으로 요청하는 웹페이지</title>').replace('figma.pdf','figma-web.pdf').replace('06_Figma의_쓰임','07_그림으로_요청하는_웹페이지')
    fig=lambda x,c,k='':f'<figure><div class="fr {k}">{x}</div><figcaption>{c}</figcaption></figure>'
    im=lambda s,a:f'<img src="img/{s}" alt="{a}">'
    sec=lambda i,n,h,k,l,x:f'<section class="sec card" id="{i}" data-s="{h}" data-k="{k}"><h2>{f"<i>{n}</i>" if n else ""}{h}</h2><p class="ld">{l}</p>{x}</section>'
    cp=lambda t:f'<div class="pr"><p>{t}</p><button class="btn copy">복사</button></div>'
    A='<span class="ar" aria-hidden="true"></span>'
    links='<p class="lk"><a href="example/words.html" target="_blank" rel="noopener">말로만 요청한 페이지 열기</a><a href="example/design.html" target="_blank" rel="noopener">그림과 함께 요청한 페이지 열기</a></p>'
    body='''<main id="main" class="wrap"><style>
.hero{padding-bottom:0;margin-bottom:28px}h2{font-size:1.55em;line-height:1.35;display:flex;gap:12px;align-items:center}h2 i{font:700 .62em "Malgun Gothic","맑은 고딕",sans-serif;flex:none;width:34px;height:34px;border-radius:50%;background:var(--main);color:#fff;display:grid;place-items:center}
h3{font-size:1.08em;margin:26px 0 12px}.ld{color:var(--sub);margin:6px 0 22px}.sec{padding:32px;margin-bottom:22px}figure{margin:0}.fr{border:1px solid var(--line);border-radius:8px;overflow:hidden;background:#fff}.fr>*{display:block;width:100%;height:auto}figcaption{margin-top:9px;font-weight:700;text-align:center;font-size:.95em}figcaption small{display:block;font-weight:400;color:var(--sub)}
.two{display:grid;grid-template-columns:1fr 1fr;gap:24px;align-items:start}.flow{display:grid;grid-template-columns:1fr 24px 1fr;gap:16px;align-items:center}.ar{justify-self:center;border:11px solid transparent;border-left:15px solid var(--main);border-right:0;margin-bottom:34px}
.do{display:grid;grid-template-columns:2.2fr 1fr;gap:26px;align-items:center;margin-top:28px;break-inside:avoid}.do h3{margin:0 0 12px;font-size:1.2em}.do ol{margin:0;padding-left:1.4em}.do li{padding:5px 0}.do li::marker{color:var(--main);font-weight:700}kbd{font:700 .92em "Malgun Gothic",sans-serif;border:1px solid #9fb1ba;border-bottom-width:3px;border-radius:5px;padding:1px 8px;background:#fff}
.ex{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:28px 26px}.ex svg{display:block;width:100%;height:auto}.ex h3{margin:10px 0 6px}.ex p{font-size:.95em;line-height:1.5;margin-top:4px}.ex b{color:var(--main);margin-right:4px}.ex li{break-inside:avoid}.sites{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);gap:18px}.sites a{text-decoration:none;display:block}.sites .fr{display:grid;height:150px;background:#eef2f4;padding:8px}.sites .fr img{width:100%;height:100%;object-fit:contain;min-height:0}.sites a:hover .fr{border-color:var(--main)}.sites b{display:block;color:var(--main);text-decoration:underline;text-underline-offset:4px;margin-top:10px}.sites p{font-size:.95em;line-height:1.5;margin-top:3px}.sites li{break-inside:avoid}.src{font-size:.86em;color:var(--sub);margin-top:14px}.act{margin:0;padding-left:1.4em}.act li{padding:3px 0}.act li::marker{color:var(--main);font-weight:700}.tip{background:var(--soft);border-radius:8px;padding:13px 18px;margin-top:20px}
table{border-collapse:collapse;width:100%}th,td{text-align:left;padding:11px 14px;border-bottom:1px solid var(--line)}th{color:var(--sub);font-weight:400;font-size:.92em}td:first-child{font-weight:700;white-space:nowrap}a.fr{display:block}
.pr{display:flex;gap:18px;align-items:flex-start;justify-content:space-between;border:1px solid #aeb8bf;border-radius:8px;padding:16px 18px}.pr p{white-space:pre-line}.pr .btn{min-height:44px;padding:0 18px;flex:none}.pr+.pr{margin-top:10px}
.lk{display:flex;flex-wrap:wrap;gap:8px 26px;margin-top:20px}.lk a{color:var(--main);font-weight:700;text-underline-offset:4px;padding-block:6px}
.ph{display:grid;grid-template-columns:2.6fr 1fr;gap:24px;align-items:start;margin-top:26px}.ph .p{max-height:560px;overflow:hidden}
.ck{display:grid;gap:8px;break-inside:avoid}h3{break-after:avoid}.ck label{display:flex;gap:12px;align-items:center;background:var(--bg);border-radius:8px;padding:12px 16px;cursor:pointer}.ck input{width:22px;height:22px;accent-color:var(--main);flex:none;margin:0}
@media (max-width:760px){.sec{padding:22px 18px}.ex{grid-template-columns:1fr}.sites{grid-template-columns:1fr}.sites .fr{height:190px}.two,.flow,.do,.ph{grid-template-columns:1fr}.ar{transform:rotate(90deg);margin:0}.pr{flex-direction:column}th,td{padding:10px 8px}}
@media print{.sec,.pr,figure,table{break-inside:avoid}.copy{display:none}}
</style>
<section class="hero"><h1>그림으로 요청하는 웹페이지</h1><p>크기와 배치는 그림으로, 동작과 내용은 말로. AI와 함께 만드는 뉴스 페이지</p></section>
'''+sec('why','','무엇이 달라질까','비교 말 그림 차이 설계도 와이어프레임','같은 주제, 다른 요청 방법','<div class="two">'+fig(im('words.webp','갈색 배경에 제목이 가운데 놓인 페이지'),'말로만 요청<small>배치는 AI가 정함</small>')+fig(im('design.webp','왼쪽 사진, 오른쪽 제목, 아래 카드 세 개가 놓인 페이지'),'그림과 함께 요청<small>배치는 내가 정함</small>')+'</div>'+links+'<p class="tip">Claude로 만든 예시 결과. 같은 요청에도 결과는 매번 조금씩 다름</p>')+sec('exact','','크기를 정확히 맞춰야 할 때','정확한 크기 픽셀 규격 썸네일 배너 자막 바 인쇄 a4 비율 대략 상황 예시','정해진 칸에 넣거나, 같은 모양을 여러 번 쓰는 경우','<ul class="ex">'+''.join(f'<li>{pair(a,b)}<h3>{h}</h3><p><b>맞출 것</b> {m}</p><p><b>어긋나면</b> {w}</p></li>' for h,m,w,a,b in EX)+'</ul><h3>실제 사이트에서 확인</h3><ul class="sites">'+''.join(f'<li><a href="{u}" target="_blank" rel="noopener"><span class="fr">{im(f"s-{k}.webp",t+" 화면 일부")}</span><b>{t}</b></a><p>{x}</p></li>' for k,t,u,x in SITES)+'</ul><p class="src">그림을 누르면 새 탭에서 열림. 화면 출처: 각 사이트. 사람 얼굴과 기사 제목은 흐리게 처리, 주황색 표시는 수업용</p><h3>10분 활동</h3><ol class="act"><li>MBC 뉴스 첫 화면을 보며 종이에 네모로만 옮겨 그리기</li><li>크기가 똑같은 네모끼리 같은 색으로 칠하기</li><li>유튜브 목록에서 로고가 다른 자리에 있는 썸네일 찾기</li></ol><h3>대략이면 충분한 때</h3><table><tbody><tr><td>아이디어 스케치</td><td>무엇을 어디에 둘지만 정하는 단계</td></tr><tr><td>글이 대부분인 웹페이지</td><td>글 길이에 따라 높이가 저절로 변함</td></tr><tr><td>휴대폰과 PC에서 함께 보는 화면</td><td>기기마다 너비가 달라 숫자보다 비율과 순서가 중요</td></tr></tbody></table><p class="tip">이번 실습의 기준: 사진과 제목은 비율이 비슷하면 충분. 카드 세 개는 크기와 간격을 똑같이</p>')+sec('paper',1,'종이에 그리기','손그림 스케치 연필 5분','5분. 잘 그리기보다 자리 정하기','<div class="two">'+fig(im('sketch.webp','종이에 손으로 그린 배치'),'손그림 예시')+'<table><tbody><tr><td>네모</td><td>사진과 카드 자리</td></tr><tr><td>대각선 네모</td><td>사진이라는 표시</td></tr><tr><td>긴 줄</td><td>글자 자리</td></tr><tr><td>크기</td><td>중요할수록 크게</td></tr></tbody></table></div>')+sec('draw',2,'Figma로 옮기기','피그마 프레임 사각형 텍스트 복제 크기 숫자 따라하기','figma.com 로그인, 새 Design 파일에서 시작. 네모와 글자만 사용','<figure style="max-width:680px;margin:auto"><div class="fr">'+im('bar.webp','Figma 아래쪽 도구 막대')+'</div><figcaption>아래쪽 도구 막대<small>왼쪽부터 선택, 프레임, 사각형, 펜, 글자</small></figcaption></figure>'
+''.join(f'<div class="do"><figure><a class="fr" href="img/f-{f}.webp" target="_blank" rel="noopener">{im(f"f-{f}.webp",a)}</a></figure><div><h3>{h}</h3><ol>{"".join(f"<li>{x}</li>" for x in l)}</ol></div></div>' for f,h,a,l in(
('frame','<kbd>F</kbd> 프레임','가로 1200 세로 760 프레임이 놓인 Figma 화면',('<kbd>F</kbd> 누르고 빈 곳에 드래그','오른쪽 W에 1200, H에 760 입력','<kbd>Shift</kbd> + <kbd>1</kbd> 로 전체 보기')),
('box','<kbd>R</kbd> 네모','사진 자리 네모와 카드 네모가 놓인 화면',('<kbd>R</kbd> 누르고 프레임 안에 드래그','X, Y에 위치 입력','W, H에 크기 입력','Fill에 색 번호 입력')),
('text','<kbd>T</kbd> 글자','제목 글자를 넣고 크기를 50으로 바꾼 화면',('<kbd>T</kbd> 누르고 자리 클릭','실제 들어갈 제목 입력, <kbd>Esc</kbd>','글자 크기 50, <kbd>Ctrl</kbd> + <kbd>B</kbd> 로 굵게')),
('copy','<kbd>Ctrl</kbd> + <kbd>D</kbd> 복제','카드를 두 번 복제해 세 개를 나란히 놓은 화면',('카드 네모 클릭, <kbd>Shift</kbd> 누르고 글자 클릭','<kbd>Ctrl</kbd> + <kbd>D</kbd> 로 복제, 옆으로 드래그. 두 번 반복','글자 더블클릭, 새 제목으로 변경'))))
+'<h3>자리와 크기</h3><table><thead><tr><th>네모</th><th>X</th><th>Y</th><th>W 가로</th><th>H 세로</th><th>색</th></tr></thead><tbody>'+''.join('<tr>'+''.join(f'<td>{c}</td>' for c in r)+'</tr>' for r in(('메뉴 줄',0,0,1200,80,'EEF2F4'),('사진',40,120,540,360,'C5D0D6'),('카드 1',40,520,360,200,'E0E7EA'),('카드 2',420,520,360,200,'E0E7EA'),('카드 3',800,520,360,200,'E0E7EA')))+'</tbody></table><p class="tip">단축키가 안 될 때: 한/영 키를 눌러 영문 상태로 변경</p>')+sec('export',3,'그림으로 내보내기','png export 저장 파일 다운로드','프레임 전체를 PNG 그림 한 장으로 저장','<div class="do"><figure><div class="fr">'+im('f-export.webp','프레임을 선택하고 Export에서 PNG를 고른 화면')+'</div></figure><div><ol><li>프레임 이름 Frame 1 클릭</li><li>오른쪽 맨 아래 Export 옆 + 클릭</li><li>PNG 확인</li><li>Export Frame 1 클릭</li></ol><p class="lk"><a href="img/plan.png" target="_blank" rel="noopener">연습용 설계도 그림 열기</a></p></div></div><p class="tip">한글 화면에서는 Export가 내보내기로 표시</p>')+sec('ask',4,'AI에 두 번 요청하기','프롬프트 챗지피티 제미나이 클로드 첨부 복사','ChatGPT, Gemini, Claude 중 하나. 요청마다 새 대화로 시작','<h3 style="margin-top:0">첫 번째: 말로만</h3>'+cp(P1)+'<h3>두 번째: 설계도 그림을 첨부하고</h3>'+cp(P2)+'<h3>그림과 말의 역할</h3><table><thead><tr><th>그림으로 보여 줄 것</th><th>말로 알려 줄 것</th></tr></thead><tbody><tr><td>배치와 순서</td><td>누르면 생기는 일</td></tr><tr><td>크기 비율</td><td>꼭 지킬 크기 숫자</td></tr><tr><td>여백과 묶음</td><td>휴대폰에서의 배치</td></tr></tbody></table><p class="tip">결과 확인: 받은 HTML 파일을 더블클릭, 인터넷 창에서 열기</p>')+sec('compare',5,'두 결과 비교하기','확인 체크 모바일 휴대폰 펼치기','설계도 옆에 놓고 하나씩 확인','<div class="flow">'+fig(im('plan.png','뉴스 페이지 설계도'),'설계도')+A+fig(im('design.webp','설계도대로 만들어진 뉴스 페이지'),'완성된 페이지')+'</div><div class="ph">'+fig(im('open.webp','첫 번째 카드를 눌러 내용이 펼쳐진 모습'),'카드를 누른 모습<small>말로 알려 준 동작</small>')+fig(im('phone.webp','휴대폰에서 한 줄로 놓인 모습'),'휴대폰 모습','p')+'</div>'+links+'<h3>확인할 것</h3><div class="ck">'+''.join(f'<label><input type="checkbox">{x}</label>' for x in('사진과 제목의 자리가 설계도와 같음','카드 세 개의 크기가 같음','적어 둔 글자와 숫자가 그대로임','카드를 누르면 내용이 펼쳐짐','창을 좁히면 한 줄로 바뀜'))+'</div>')+sec('fix',6,'한 번에 하나씩 고치기','수정 요청 프롬프트 다시','다른 곳을 찾아 짧게 다시 요청',''.join(map(cp,P3))+'<p class="tip">배치를 크게 바꿀 때: 말로 설명하기보다 Figma 설계도를 고쳐 다시 첨부</p>')+'''</main>
<footer>AI 데이터 저널리스트 과정 수업 자료. 기사와 숫자는 연습용 가상 데이터, 사진은 AI 생성 이미지</footer>
<script src="../lesson.js"></script><script>
document.querySelectorAll('.copy').forEach(b=>b.onclick=async()=>{const p=b.previousElementSibling;let ok=true;
try{await navigator.clipboard.writeText(p.textContent)}catch{const r=document.createRange();r.selectNodeContents(p);const s=getSelection();s.removeAllRanges();s.addRange(r);ok=document.execCommand('copy')}
b.textContent=ok?'복사 완료':'Ctrl+C 누르기';setTimeout(()=>b.textContent='복사',1800)});
</script></body></html>'''
    open(D+'index.html','w').write(head+body)
    h=open(S+'index.html').read()
    if 'href="figma-web/"' not in h:
        li=[x for x in re.findall(r'<li class="card".*?</li>',h,re.S) if 'href="figma/"' in x][0]
        n=li.replace('figma/figma.pdf','figma-web/figma-web.pdf').replace('href="figma/"','href="figma-web/"').replace('06_Figma의_쓰임','07_그림으로_요청하는_웹페이지').replace('<b>Figma의 쓰임</b>','<b>그림으로 요청하는 웹페이지</b>')
        n=re.sub(r'<p>.*?</p>','<p>종이 스케치, Figma 설계도, AI 요청, 비교와 수정까지 여섯 단계 실습</p>',n)
        open(S+'index.html','w').write(h.replace(li,li+n))
