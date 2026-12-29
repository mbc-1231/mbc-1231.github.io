"""검색 목록과 PDF 다시 만들기. 수업 내용을 고친 뒤 실행
   실행: CHROME=/usr/bin/google-chrome python3 build.py
   수업 추가: LESSONS에 (폴더, 이름, PDF 파일, 가로 여부) 한 줄 추가"""
import json,os
from playwright.sync_api import sync_playwright
from pypdf import PdfReader,PdfWriter
D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'site')
LESSONS=[('ot','오리엔테이션','ot.pdf',False),('data','데이터와 데이터베이스','data.pdf',False),('data-terms','데이터 용어 사전','terms.pdf',True),('units','수업 조각','units.pdf',True),('tools','도구 실습','tools.pdf',False),('figma','Figma의 쓰임','figma.pdf',False),('figma-web','그림으로 요청하는 웹페이지','figma-web.pdf',False)]
TAGS=['출석','시간표','영상','데이터베이스','SQL','파이썬','프로젝트','저작권']
JS='''([d,n])=>[...document.querySelectorAll('[data-s]')].map(e=>{const c=e.cloneNode(true);c.querySelectorAll('style,[data-s]').forEach(x=>x.remove());c.querySelectorAll('h1,h2,h3,p,li,dt,dd,time,small,summary,span,td,th,button,b,em').forEach(x=>x.append(' '));return{lesson:n,title:e.dataset.s,url:d+'/#'+e.id,keys:e.dataset.k,text:c.textContent.replace(/\\s+/g,' ').trim()}})'''
def save(paths,out,title):
    w=PdfWriter()
    for p in paths:
        for page in PdfReader(p).pages: w.add_page(page)
    if len(paths)==1:
        for page in w.pages:
            for im in page.images:   # 사진을 JPEG로 바꿔 용량 줄이기
                if im.image.width>300: im.replace(im.image.convert('RGB'),quality=82)
    w.metadata=None;w.add_metadata({'/Title':title,'/Producer':''})   # 만든 날짜는 넣지 않음
    with open(out,'wb') as f: w.write(f)
rows=[];made=[]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME') or None)
    for d,n,f,wide in LESSONS:
        g=b.new_page(viewport={'width':1100,'height':800});g.goto('file://'+D+f'/{d}/index.html');rows+=g.evaluate(JS,[d,n])
        g.evaluate('window.printAll&&printAll()');g.evaluate("Promise.all([...document.images].map(i=>i.decode().catch(()=>{})))");out=f'{D}/{d}/{f}';tmp='/tmp/_'+f
        if wide: g.pdf(path=tmp,prefer_css_page_size=True,print_background=True)
        else: g.pdf(path=tmp,format='A4',scale=.68,print_background=True,margin=dict(top='9mm',bottom='9mm',left='0',right='0'))
        save([tmp],out,n);made.append(out)
save(made,D+'/all.pdf','AI 데이터 저널리스트 과정 수업 자료')
open(D+'/search.js','w').write('/* 첫 화면 검색 목록. build.py로 생성 */\nconst TAGS='+json.dumps(TAGS,ensure_ascii=False)+';\nconst PAGES='+json.dumps(rows,ensure_ascii=False,indent=1)+';\n')
for f in made+[D+'/all.pdf']: r=PdfReader(f);print(os.path.basename(f),len(r.pages),'쪽',os.path.getsize(f)//1024,'KB',dict(r.metadata))
