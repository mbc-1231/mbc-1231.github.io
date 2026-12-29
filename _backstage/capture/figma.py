# Figma 페이지 그림: python3 capture/figma.py <인터페이스 캡처> <새 파일 캡처>. 주소, 계정 이름은 잘라내거나 가림
import sys,os
from PIL import Image,ImageDraw
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../site/figma/img/')
w=lambda p:(lambda i:Image.alpha_composite(Image.new('RGBA',i.size,'white'),i).convert('RGB'))(Image.open(p).convert('RGBA'))
a=w(sys.argv[1]).crop((0,42,1142,699));d=ImageDraw.Draw(a);d.ellipse((911,11,940,37),fill='#c9d2d7')
a.save(O+'screen.webp',quality=90,method=6)
b=w(sys.argv[2]).crop((0,200,412,548));b.save(O+'new.webp',quality=92,method=6)
for n,s in(('wide','wide'),('cafe','bing')):
    i=Image.open(f'/tmp/early/{s}.jpg').convert('RGB');w,h=i.size;t=int(w*9/16);y=max(0,(h-t)//3);i.crop((0,y,w,min(h,y+t))).resize((960,540)).save(O+n+'.webp',quality=84,method=6)
