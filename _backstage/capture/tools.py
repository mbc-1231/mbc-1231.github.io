# Drive '01_수업자료' 문서에서 꺼낸 캡처 → site/tools/img. 사용: python3 capture/tools.py <문서별 media 폴더가 있는 곳>
import sys,os
from PIL import Image,ImageDraw
D=sys.argv[1];O=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/site/tools/img/'
def c(n,src,box=None,masks=()):
    im=Image.open(f'{D}/{src[0]}/media/image{src[1]}.{"jpg" if src[0]=="gamma" else "png"}').convert('RGB');d=ImageDraw.Draw(im)
    for m in masks: d.rectangle(m[:4],fill=im.getpixel(m[4] if len(m)>4 else (m[0]-2,m[1]-2)))
    if box: im=im.crop(box)
    im.save(O+n+'.webp',quality=88,method=6)
N='notion';F='flow';Y='yt';G='gamma';C='case';dlg=(335,38,1228,718);R=(1235,0,1568)
c('n-join',(N,14),(20,105,1432,761));c('n-set',(N,6));c('n-more',(N,16),(0,0,331,700));c('n-toc',(N,2),(0,0,375,170))
c('n-slash',(N,1),(12,30,365,434));c('n-icon',(N,8),(20,30,480,130));c('n-emoji',(N,10));c('n-pub',(N,5));c('n-pubbar',(N,3),(20,18,679,62));c('n-dup',(N,15));c('n-exp',(N,12),(4,4,385,392))
c('f-home',(F,12),None,[(1290,208,1500,240)]);c('f-new',(F,8),(1180,0,1568,560),[(1290,208,1500,240)])
c('f-set1',(F,1),(*R,460));c('f-set2',(F,3),(*R,460));c('f-set3',(F,5),(*R,460));c('f-ask',(F,9),(*R,758));c('f-ok',(F,10));c('f-vid',(F,11));c('f-add',(F,7),(420,100,1150,650));c('f-ext',(F,2),(0,60,1120,640));c('f-line',(F,6));c('f-down',(F,4),(0,0,1568,640))
c('y-new',(Y,5));c('y-file',(Y,4),dlg);c('y-info',(Y,3),dlg);L=[(912,524,1122,552)]
c('y-kid',(Y,8),dlg,L);c('y-ai',(Y,10),dlg,[(908,598,1124,624)]);c('y-check',(Y,9),dlg);c('y-open',(Y,6),dlg);c('y-link',(Y,7),(545,95,1024,660),[(584,437,944,476)]);c('y-list',(Y,2),(250,60,1568,380))
W=[(83,14,266,46,(300,12))]
c('g-login',(G,12));c('g-home',(G,13),None,W);c('g-ask',(G,19),None,W);c('g-plan',(G,10));c('g-make',(G,18));c('g-done',(G,15));c('g-idea',(G,7));c('g-fix',(G,4));c('g-cmp',(G,17));c('g-style',(G,11));c('g-exp',(G,6),(360,50,1220,720))
c('c-ex1',(C,1));c('c-ex2',(C,4));c('b-find',(C,12),(230,0,1000,560));c('b-new',(C,3),(0,0,1568,425));c('b-main',(C,14));c('b-file',(C,13));c('b-sum',(C,8));c('b-url',(C,7),(20,14,612,555));c('b-web',(C,9));c('b-map',(C,10));c('b-gem',(C,11),(0,0,1008,718))
