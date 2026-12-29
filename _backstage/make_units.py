"""조각 수업 페이지(site/units)와 강사용 흐름 점검표(review) 만들기"""
import json,re,sys,os
B=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,B+'/capture')
from steps import *
ST_CODE=ST
# 단계: 이름, 진한 색, 옅은 색
ST=[('AI 뉴스 영상','#234b63','#eaf0f2'),('AI 도구와 자동화','#234b63','#eaf0f2'),('웹 기초','#234b63','#eaf0f2'),('도메인 뉴스','#234b63','#eaf0f2'),('윤리와 가짜 뉴스','#234b63','#eaf0f2'),('팩트체킹과 AI 서비스','#234b63','#eaf0f2'),('시각화','#234b63','#eaf0f2'),('팀 프로젝트','#234b63','#eaf0f2'),('마무리','#234b63','#eaf0f2')]
# 일차 | 날짜 | 단계 | 조각들.  조각 뒤 기호: R 실행 화면, P 공개 화면, L 로그인 화면 필요, D 그림.  =이름 은 완성된 조각
FLOW='''1|12/31|0|오리엔테이션=@ot D;뉴스 영상의 구성=news D;FigJam 스토리보드 L
2|1/4|0|Figma AI로 이미지 만들기 L;배경 제거와 확장 L;썸네일 만들기=thumb L
3|1/5|0|좋은 이미지 프롬프트=prompt D;생성 도구 비교: Leonardo, Kling=tools L;Google Vids로 영상 만들기=vids L
4|1/6|0|이미지를 영상으로: Runway=runway L;Dreamina로 장면 만들기 L
5|1/7|0|AI 앵커 만들기: HeyGen, Synthesia L;AI 인물 사용 규칙=rule D
6|1/8|0|무료 음성 만들기: edge-tts R;ElevenLabs와 Typecast L;배경음악 만들기: Gemini=music L;Suno, Udio 비교 L
7|1/11|0|Vrew AI 목소리와 자막=vrew L;CapCut 편집=capcut L;세로 숏폼 화면=shorts D
8|1/12|0|Premiere Pro 맛보기 L;YouTube에 올리기=youtube L;Figma Buzz 썸네일 L
9|1/13|1|ChatGPT, Gemini, 뤼튼 비교 L;Notebook LM으로 요약=notebook L
10|1/14|1|n8n의 구조: 트리거와 노드 R;뉴스 요약 봇 L
11|1/15|1|n8n 조건과 예약 R;내 자동화 발표 D
12|1/18|1|바이브 코딩: AI에게 부탁하는 법 D;첫 페이지 만들기 L
13|1/19|1|AI 활용 사례 찾기 P
14|1/20|1|사례 비교표 만들기 D
15|1/21|1|사례 발표와 평가 D
16|1/22|2|HTML 첫 페이지=html R;제목, 문단, 목록, 이미지=html R
17|1/25|2|CSS로 꾸미기=css R;휴대폰 화면 맞추기 R
18|1/26|2|버튼을 누르면 움직이는 화면=js R;변수와 조건 R
19|1/27|2|F12 개발자 도구 L;공개 데이터 불러오기 R
20|1/28|2|GitHub 저장소와 커밋 L;github.io로 공개하기 L
21|1/29|2|크롤링과 robots.txt P;Colab에서 CSV 모으기 L
22|2/1|3|토큰과 환각 D;기사 구조와 프롬프트 D
23|2/2|3|경제 지표 읽기 P;정치, 경제 GPTs 만들기 L
24|2/3|3|사회, 문화 기사와 인권보도 D;GPTs 지침 다듬기 L
25|2/4|3|Colab 시작하기 L;파이썬 자료형과 함수 R
26|2/5|3|공공데이터포털에서 찾기 P;API로 데이터 받기 R;API 키 숨기기 R
27|2/10|3|OpenAI API 첫 호출 L;JSON으로 답 받기 R
28|2/11|3|초안에서 교열까지 기사 흐름 D;Claude Projects와 Skills L
29|2/12|3|파인튜닝이란 D;Ollama로 내 컴퓨터에서 AI 실행 R
30|2/15|3|AI 기사 검수표 D;도메인 평가 D
31|2/16|4|명예훼손, 초상권, 저작권 D;언론중재 사례 읽기 P
32|2/17|4|딥페이크와 AI 표시 D;내 결과물 점검 D
33|2/18|4|역이미지 검색과 Google Lens P;Fact Check Explorer P
34|2/19|4|사진 속 정보 확인: 메타데이터 R;SynthID와 Content Credentials P
35|2/22|4|가짜 뉴스 구별 실습 D;윤리, 가짜 뉴스 평가 D
36|2/23|5|BigKinds로 기사 찾기 P;표 불러오기=pandas-load R;고르기와 정렬=pandas-pick R
37|2/24|5|빈칸 찾고 처리하기=pandas-null R;분석 순서 CRISP-DM D
38|2/25|5|상관관계와 여론조사 오차 R;기사 속 숫자 검증 R
39|2/26|5|머신러닝이란 D;비슷한 것끼리 묶기: K-Means R
40|3/2|5|Olist 데이터 살펴보기 R;추천 시스템 맛보기 R
41|3/3|5|BeautifulSoup으로 기사 모으기 R;Selenium으로 움직이는 페이지 모으기 R
42|3/4|5|실시간 데이터 자동 수집 R
43|3/5|5|데이터 용어: 임베딩과 벡터=@data-terms D;Chroma에 기사 넣고 찾기 R
44|3/8|5|LangChain으로 근거 찾아 답하기 L;근거 없으면 답하지 않기 D
45|3/9|5|웹 화면 만들기: Streamlit=streamlit R;Streamlit 배포 L
46|3/10|6|첫 그래프와 한글 글꼴=chart R;Seaborn 그래프 R
47|3/11|6|기사용 그래프 다듬기=chart R;속기 쉬운 그래프 R
48|3/12|6|Power BI에 데이터 넣기 L;첫 대시보드 L
49|3/15|6|Power BI 지도와 테마 L;게시하기 L
50|3/16|6|Remotion 움직이는 그래프 R
51|3/17|6|카드뉴스 만들기 L;데이터 기사와 평가 D
52|3/18|7|GitHub 조직과 협업 L;Notion 칸반 L
53|3/19|7|데이터와 데이터베이스=@data D;SQL 첫 질문=sql R;MySQL과 ERD R
54|3/22|7|API 서버 만들기: FastAPI=api R;실시간 개표 화면 R
55|3/23|7|기사 템플릿과 RAG 기사 L
56|3/24|7|OBS로 발표 녹화 L
57|3/25|7|Vercel 배포 L;Supabase에 데이터 올리기 L
58|3/26|7|프로젝트 1 발표 D
59|3/29|7|주제와 팀 정하기 D;AI Agent와 MCP D
60|3/30|7|가설과 데이터 출처표 D
61|3/31|7|정보공개청구 방법 P;뉴스 30종 팩트체크 D
62|4/1|7|이상치와 패턴 찾기 R
63|4/2|7|Claude Code와 Codex로 자동화 L
64|4/5|7|Firebase와 GCP 배포 L;Docker 맛보기 R
65|4/6|7|사실과 법적 위험 점검 D
66|4/7|7|뉴스 저널 편집 L;AI 서류와 면접 준비 D
67|4/8|7|프로젝트 2 발표 D
68|4/9|7|기획과 스토리보드 L;SQLD, ADsP 안내 P
69|4/12|7|핵심 메시지 3개 뽑기 R
70|4/13|7|대시보드 만들기 L
71|4/14|7|보도 대본과 그래픽 장면 R
72|4/15|7|앵커 음성과 영상 합치기 R
73|4/16|7|예비 발표와 수정 D
74|4/19|7|대시보드와 영상 통합 L
75|4/20|7|저작권과 AI 표시 점검 D
76|4/21|7|프로젝트 3 발표 D
77|4/22|8|제작 현장 실습 1 D
78|4/23|8|제작 현장 실습 2 D
79|4/26|8|보도국 탐방 D
80|4/27|8|종합 발표와 수료식 D'''
# 강사용 점검 의견: 일차 → (문제, 제안)
CHECK={19:('데이터를 불러오지만 JSON 설명은 2/10에 처음 등장','JSON 모양 10분 먼저 보기'),20:('GitHub 공개가 API 키 숨기기(2/5)보다 앞섬','저장소에 올리면 안 되는 것 먼저 안내'),21:('파이썬 기초(2/4) 전에 크롤링 코드 실행','이날은 AI에게 부탁해 실행만, 코드 읽기는 2/4'),29:('파인튜닝이 머신러닝 개념(2/26)보다 앞섬','"학습"의 뜻 그림 한 장 추가, 또는 2/26 이후로 이동'),40:('연결된 표가 많은 Olist를 SQL 없이 분석','SQL 첫 질문을 이날로 당기기'),53:('RDB와 SQL이 오후 한 번뿐, Vector DB(3/5)보다 늦음','3/2에 SQL을 먼저 하고 이날은 설계에 집중'),64:('배포 도구 셋을 하루에 다룸','Firebase 하나만 실습, GCP와 Docker는 시연')}
S=lambda t,img,code='',side=False,note='':dict(t=t,i=img,c=code,s=side,n=note)
n=NB
U={
'news':('뉴스 영상의 구성',0,[S('뉴스 화면 속 이름','d-parts'),S('40초 뉴스, 장면 4개','d-story'),S('만드는 순서와 도구','d-order')]),
'thumb':('썸네일 만들기',0,[S('Gemini에 한 문장으로 부탁','thumb1','공룡머리위로 행성이 떨어지는 유튜브 영상의 썸네일을 만들어줘',1,'글자는 크고 짧게, 작은 화면에서도 읽히는지 확인')]),
'prompt':('좋은 이미지 프롬프트',0,[S('한 문장으로 시작','dino','공룡이 아나운서처럼 뉴스데스크에 앉아 있는 모습만들어줘',1,'그림 속 글자는 꼭 확인. ASTEROID가 ASTORID로 잘못 나온 예'),S('여섯 칸을 채우면 원하는 장면에 가깝게','d-formula')]),
'tools':('생성 도구 비교',0,[S('같은 장면 부탁, 도구마다 다른 결과','d-cmp','',0,'확인할 것: 바리스타 1명, 손님 2명, 컵 2개, 왼쪽 창문'),S('Leonardo: 문장 넣고 비율 고르기','leo1'),S('Kling: 비디오 생성, 모델 고르기','kling1')]),
'vids':('Google Vids로 영상 만들기',0,[S('구글 앱 목록에서 Vids 열기','vids1'),S('Veo 누르고 장면 쓰기','vids2','커다란 공룡이 숲의 나무를 하나씩 밀면서 숲의 나무가 쓰러지고 숲사이로 머리만 보이는 공룡 무리 웅장한 스케일로 만들어줘',1),S('마음에 들면 삽입','vids3'),S('연장으로 다음 장면 이어 붙이기','vids4'),S('MP4로 내려받기','vids5')]),
'runway':('이미지를 영상으로',0,[S('영상 문장에는 움직임만','d-move'),S('Runway: 이미지 올리고 움직임 쓰기','run1','',0,'보내기 전 남은 크레딧 확인'),S('Leonardo: 첫 장면 이미지 넣기','leo2')]),
'rule':('AI 인물 사용 규칙',0,[S('써도 되는 얼굴, 안 되는 얼굴','d-rule'),S('AI 제작 표시','d-label')]),
'music':('배경음악 만들기',0,[S('음악 만들기 선택','music1'),S('영상 장면을 올리고 부탁','music2'),S('가사가 싫으면 다시 부탁','music3'),S('MP3로 내려받기','music4','',0,'공개나 수익 창출 전 이용 조건 확인')]),
'vrew':('Vrew AI 목소리와 자막',0,[S('AI 목소리로 시작하기','vrew1'),S('대본 쓰고 확인','vrew2'),S('목소리와 자막 함께 확인','vrew3'),S('다른 목소리로 바꾸기','vrew4'),S('내보내기','vrew5')]),
'capcut':('CapCut 편집',0,[S('새로 만들기','cap1'),S('영상 파일 끌어다 놓기','cap2'),S('아래 타임라인에서 순서 확인','cap3'),S('음악 검색하고 끌어오기','cap4'),S('음악 길이를 영상에 맞추기','cap5'),S('MP4로 내보내기','cap6')]),
'shorts':('세로 숏폼 화면',0,[S('가로와 세로 비교','d-ratio'),S('버튼에 가려지는 자리 비우기','d-safe')]),
'youtube':('YouTube에 올리기',0,[S('만들기, 동영상 업로드','yt1'),S('파일 끌어다 놓기','yt2'),S('제목과 설명 쓰기','yt3'),S('썸네일 넣기','yt6'),S('아동용 여부 고르기','yt4'),S('공개 범위 고르고 게시','yt5','',0,'수업 연습은 일부 공개. 링크를 아는 사람만 시청')]),
'notebook':('Notebook LM으로 요약',1,[S('왼쪽 자료, 가운데 질문, 오른쪽 결과물','nlm1','',0,'내가 올린 자료를 바탕으로 답변'),S('버튼 하나로 만드는 결과물','nlm2')]),
'html':('HTML 첫 페이지',2,[S('제목 한 줄이 웹페이지로','html1',H.split('\n')[0],1),S('문단과 목록 더하기','html2',H,1),S('그림과 링크까지','html3',HI,1)]),
'css':('CSS로 꾸미기',2,[S('꾸미기 전','css1','(CSS 없음)',1),S('글꼴과 색 바꾸기','css2',C1,1),S('간격과 상자 만들기','css3',C2,1)]),
'js':('버튼을 누르면 움직이는 화면',2,[S('누르기 전','js0',J,1),S('누른 뒤','js1','',0),S('숫자를 넣어 계산하기','js2',J2,1)]),
'pandas-load':('표 불러오기',5,[S('실습 화면 전체 모습','lab-full','',0,'왼쪽은 파일 목록, 오른쪽은 코드와 결과. Colab도 비슷한 구조'),S('CSV 파일이 표로','pandas-load1',n['pandas-load'][0]),S('몇 줄, 몇 칸인지','pandas-load2',n['pandas-load'][1],0,'9행 4열'),S('빈칸과 자료형 한눈에','pandas-load3',n['pandas-load'][2],0,'가격만 8개. 빈칸이 하나 있다는 신호')]),
'pandas-pick':('고르기와 정렬',5,[S('필요한 열만 고르기','pandas-pick1',n['pandas-pick'][0]),S('사과 행만 고르기','pandas-pick2',n['pandas-pick'][1]),S('비싼 순서로 3개','pandas-pick3',n['pandas-pick'][2])]),
'pandas-null':('빈칸 찾고 처리하기',5,[S('NaN이 빈칸','pandas-null1',n['pandas-null'][0]),S('열마다 빈칸 세기','pandas-null2',n['pandas-null'][1]),S('0으로 채우면 평균이 틀려짐','pandas-null3',n['pandas-null'][2],0,'4,680원이 3,900원으로 바뀜. 잘못된 기사로 이어지는 실수'),S('빈칸 있는 행 빼기','pandas-null4',n['pandas-null'][3])]),
'streamlit':('웹 화면 만들기: Streamlit',5,[S('파이썬 코드가 웹 화면으로','st1',ST_CODE,1),S('품목 고르기','st2'),S('고르면 숫자와 그래프도 변화','st3')]),
'chart':('첫 그래프와 한글 글꼴',6,[S('한글이 네모로 깨진 그래프','chart1',n['chart'][0]),S('글꼴 한 줄로 해결','chart2',n['chart'][1],0,'처음 한 번 설치: pip install koreanize-matplotlib'),S('기사에 쓸 수 있는 그래프로','chart3',n['chart'][2],0,'세로축을 0부터 시작해 과장 방지. 제목, 단위, 출처 표시')]),
'sql':('SQL 첫 질문',7,[S('표를 데이터베이스에 넣기','sql1',n['sql'][0]),S('배추만, 비싼 순서로','sql2',n['sql'][1]),S('품목별로 묶어 평균 내기','sql3',n['sql'][2])]),
'api':('API 서버 만들기: FastAPI',7,[S('주소를 열면 데이터가 나옴','api1',API,1,'실행: uvicorn main:app'),S('자동으로 생기는 설명서 /docs','api2'),S('사과를 넣고 Execute','api3'),S('돌아온 답','api4')])}
days=[]
for l in FLOW.split('\n'):
    d,dt,s,us=l.split('|');L=[]
    for u in us.split(';'):
        nm,src=u.rsplit(' ',1);nm,_,k=nm.partition('=')
        L.append([nm,src,k])
    days.append([int(d),dt,int(s),L])
for d in days:
    for u in d[3]: assert not u[2] or u[2][0]=='@' or u[2] in U,u
order=[]
for d in days:
    for u in d[3]:
        if u[2] in U and u[2] not in order: order.append(u[2])
assert set(order)==set(U)
from PIL import Image
wh={s['i']:Image.open(f'{B}/site/units/img/{s["i"]}.webp').size for k in U for s in U[k][2]}
src=open(B+'/site/data-terms/index.html').read()
head=src[src.index('<header'):src.index('</header>')+9]
T=open(B+'/units_template.html').read()
def make(path,review):
    base='../' if not review else '../site/'
    h=re.sub(r'<header.*?</header>','',T,flags=re.S)
    data=dict(ST=ST,days=days,U={k:dict(t=U[k][0],s=U[k][1],p=U[k][2]) for k in order},wh=wh,check=CHECK if review else {},review=review)
    top=head.replace(' aria-current=page','').replace('용어 검색','조각 검색').replace('href="terms.pdf" download="03_데이터_용어_사전.pdf"','href="units.pdf" download="04_수업_조각.pdf"')
    if review: top=re.sub(r'<a class="s pdf".*?</a>','',top).replace('href="../','href="../site/')
    out=T.replace('%%BASE%%',base).replace('%%CSV%%','price.csv' if not review else '../site/units/price.csv').replace('%%IMG%%','img/' if not review else '../site/units/img/').replace('%%TOP%%',top).replace('%%TITLE%%','전체 흐름 점검표' if review else '수업 조각').replace('%%H1%%','80일 수업 흐름 점검' if review else '80일 수업 흐름').replace('%%P%%','조각 번호로 알려 주면 수정. 색 상자는 순서 점검 의견' if review else '날짜별 수업 단위. 완성된 항목은 화면과 함께 열림').replace('%%DATA%%',json.dumps(data,ensure_ascii=False).replace('</','<\\/'))
    os.makedirs(os.path.dirname(path),exist_ok=True);open(path,'w').write(out)
make(B+'/site/units/index.html',False);make(B+'/review/index.html',True)
from collections import Counter
c=Counter(u[1] for d in days for u in d[3]);print('조각',sum(c.values()),dict(c),'완성 조각',len(U),'화면',sum(len(U[k][2]) for k in U))
