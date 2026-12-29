# 학생용 공개본 만들기: python3 publish.py -> /home/claude/pub/site (backstage/site는 그대로 둠)
#  바꾸는 것: 노션 주소 가림, 허락 확인 전인 발표 예시와 MBC 화면 제외, PDF와 검색 목록 재생성
import os,re,shutil,subprocess,sys
from io import BytesIO
from PIL import Image,ImageDraw,ImageFont
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));P='/home/claude/pub';S=P+'/site/'
shutil.rmtree(P,ignore_errors=True);os.makedirs(P);shutil.copytree(H+'/site',S);shutil.copy(H+'/build.py',P)
F=lambda z:ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}','Noto Sans CJK KR']).decode(),z)
def mask(f,b,bg,t,xy,z,c):
    i=Image.open(S+'tools/img/'+f).convert('RGB');d=ImageDraw.Draw(i);d.rectangle(b,fill=bg);d.text(xy,t,font=F(z),fill=c,anchor='lm');i.save(S+'tools/img/'+f,quality=92,method=6)
mask('n-pub.webp',(28,93,138,113),'#fff','내주소.notion.site',(30,103),12,'#37352f');mask('n-pub.webp',(172,93,386,113),'#fff','내 페이지',(173,103),12,'#37352f')
i=Image.open(S+'tools/img/n-pubbar.webp').convert('RGB');bg=i.getpixel((5,22));mask('n-pubbar.webp',(4,8,374,40),bg,'이 페이지는 내주소.notion.site에 게시되어 있습니다.',(15,26),15,'#337ea9')
# MBC 두 화면: 배치만 옮긴 그림
R=lambda x,y,w,h,f,s='':f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{f}" {s}/>'
O='fill-opacity="0" stroke="#f07a24" stroke-width="5"'
T=lambda x,y,s:f'<text x="{x}" y="{y}" font-size="30" font-weight="700" text-anchor="middle" fill="#a8481a">{s}</text>'
m=R(0,0,806,392,'#fff')+R(13,0,780,149,'#b9c7ce')+''.join(R(x,190,180,100,'#dde6ea')+R(x,190,180,100,'#fff',O)+T(x+90,251,'180')+R(x,308,160,12,'#c9d3d8')+R(x,332,120,12,'#c9d3d8') for x in(13,213,413,613))
y=R(0,0,724,212,'#fff')+''.join(R(x,8,347,196,'#b9c7ce')+R(x+20,136,230,18,'#fff')+R(x+20,166,180,18,'#fff')+R(x+296,10,48,34,'#234b63')+R(x+296,10,48,34,'#fff',O) for x in(7,370))
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'))
    for n,w,h,x in(('s-mbc',806,392,m),('s-yt',724,212,y)):
        g=b.new_page(viewport=dict(width=w,height=h));g.set_content(f'<style>body{{margin:0;font-family:"Noto Sans CJK KR"}}svg{{display:block}}</style><svg width="{w}" height="{h}">{x}</svg>')
        Image.open(BytesIO(g.screenshot())).convert('RGB').save(S+f'figma-web/img/{n}.webp',quality=92,method=6)
t=open(H+'/make_tools.py').read();n=t.count('\n')
t=re.sub(r"\n \('발표자료 예시',[^\n]*",'',t);assert t.count('\n')==n-1
t=t.replace("A1,'c-ex2','발표 준비'","A1,'g-idea','발표 준비'");assert 'c-ex' not in t
open(P+'/make_tools.py','w').write(t);subprocess.run([sys.executable,P+'/make_tools.py'],check=True)
for x in('c-ex1','c-ex2'): os.remove(S+f'tools/img/{x}.webp')
def edit(f,pairs):
    s=open(S+f).read()
    for a,b in pairs:
        s2=s.replace(a,b)
        assert s2!=s,(f,a);s=s2
    open(S+f,'w').write(s)
edit('figma-web/index.html',[('화면 출처: 각 사이트. 사람 얼굴과 기사 제목은 흐리게 처리, 주황색 표시는 수업용','MBC 두 그림은 배치만 옮겨 그린 것. 나머지 화면 출처: KRDS, Google. 주황색 표시는 수업용'),('MBC 뉴스 첫 화면 화면 일부','MBC 뉴스 첫 화면의 배치를 옮긴 그림'),('MBC뉴스 유튜브 화면 일부','MBC뉴스 유튜브 목록의 배치를 옮긴 그림')])
subprocess.run([sys.executable,P+'/build.py'],check=True)
