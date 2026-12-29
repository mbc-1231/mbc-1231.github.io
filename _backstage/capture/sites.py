# 예시 사이트 작은 그림: python3 capture/sites.py (원본 /tmp/s_*.jpg, 1280x900). 사람 얼굴과 기사 제목은 흐리게, 크기 표시만 추가
import os,subprocess
from PIL import Image,ImageDraw,ImageFont,ImageFilter
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../site/figma-web/img/')
F=ImageFont.truetype(subprocess.check_output(['fc-match','-f','%{file}','Noto Sans CJK KR:bold']).decode(),30);C='#f07a24'
def blur(i,b,r=9):
    i.paste(i.crop(b).filter(ImageFilter.GaussianBlur(r)),b)
def tag(d,x,y,t):
    w=d.textlength(t,font=F);d.rectangle((x-w/2-8,y-22,x+w/2+8,y+22),fill=C);d.text((x,y),t,font=F,fill='#fff',anchor='mm')
i=Image.open('/tmp/s_mbc.jpg').convert('RGB');print(i.size)
for b in((33,179,813,619),(831,232,1234,615),(33,660,813,858)): blur(i,b,8)
for x in(33,233,433,633):  # 흐림이 번진 칸 사이를 원래 여백으로
    ImageDraw.Draw(i).rectangle((x+181,655,x+199,760),fill='#fff')
d=ImageDraw.Draw(i)
for x in(33,233,433,633): d.rectangle((x,660,x+180,760),outline=C,width=4);tag(d,x+90,710,'180')
i.crop((20,470,826,862)).save(O+'s-mbc.webp',quality=88,method=6)
i=Image.open('/tmp/s_yt.jpg').convert('RGB');logo=[(786,566,833,598),(1149,566,1196,598)];keep=[i.crop(b) for b in logo]
for b in((487,564,834,760),(850,564,1197,760)): blur(i,b,11)
for b,k in zip(logo,keep): i.paste(k,b[:2])
ImageDraw.Draw(i).rectangle((835,560,849,764),fill='#fff');d=ImageDraw.Draw(i)
for b in logo: d.rectangle((b[0]-3,b[1]-3,b[2]+2,b[3]+3),outline=C,width=3)
i.crop((480,556,1204,768)).save(O+'s-yt.webp',quality=90,method=6)
i=Image.open('/tmp/s_ads.jpg').convert('RGB');ImageDraw.Draw(i).rounded_rectangle((278,827,532,857),radius=4,outline=C,width=3);i.crop((268,632,640,882)).save(O+'s-ads.webp',quality=92,method=6)
i=Image.open('/tmp/s_krds.png').convert('RGBA');w=Image.new('RGBA',i.size,'white');w.alpha_composite(i);w.convert('RGB').save(O+'s-krds.webp',quality=92,method=6)
