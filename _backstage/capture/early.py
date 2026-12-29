# 초반 수업(12/31~1/13) 화면: 노션 캡처를 자르고 이름·메일을 가린 뒤 webp로 저장. 사용: python3 capture/early.py <캡처 폴더>
import sys,glob,os
from PIL import Image,ImageDraw
D=sys.argv[1];O=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/site/units/img/'
def g(tag): return Image.open(glob.glob(f'{D}/*-{tag}-*')[0]).convert('RGB')
def cut(name,tag,box=None,masks=(),w=1500):
    im=g(tag);d=ImageDraw.Draw(im)
    for m in masks: d.rectangle(m[:4],fill=im.getpixel((m[0]-3,m[1]-3)) if len(m)<5 else m[4])
    if box: im=im.crop(box)
    if im.width>w: im=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS)
    im.save(O+name+'.webp',quality=86,method=6)
cut('cap1','q8l67q',(0,40,1130,700))
cut('cap2','avv47k',(0,44,1349,1010),[(116,60,278,84,'#121212'),(660,802,838,822,'white')])
cut('cap3','7gw8p9',(0,44,1510,1155),[(118,60,278,84,'#121212'),(370,115,650,134,'white')])
cut('cap4','rjgjpz',(0,43,1508,1136)); cut('cap5','myvki7'); cut('cap6','xl94x1')
cut('vrew1','8pknu6')
cut('vrew2','l0csh9',(0,42,1482,600),[(78,52,120,71,'white')])
cut('vrew3','qbmcd5',(0,39,1487,600),[(83,47,125,67,'white')])
cut('vrew4','g5z0qw')
cut('vrew5','gry7ds',(0,41,1483,600),[(83,49,125,69,'white')])
cut('music1','ksmv94',(100,385,1010,918)); cut('music2','z9g32h'); cut('music3','nk431w'); cut('music4','tg8qs9')
cut('leo1','77zlrq',(0,4,1730,960)); cut('leo2','j0gv72',(0,4,1905,840)); cut('kling1','ohmlws',(0,152,1815,1275))
cut('run1','yht5g4',(640,440,1960,960),[(810,335,1750,395,'white')])
cut('vids1','i1cjpb',(45,110,397,640),[(350,128,396,175,'#cbdaf5')])
cut('vids2','8skwu4',(1508,108,1907,650)); cut('vids3','l18eq5',(1508,590,1830,885))
for n,t in(('vids4','qrua6i'),): cut(n,t,(0,46,1905,985),[(1856,50,1904,97,'#f8fafd')])
cut('vids5','vegw32',(0,45,1303,792))
cut('thumb1','uk7jla',(80,10,851,553))
cut('yt1','b728x0',(250,45,1302,285)); cut('yt2','hic6m2',(57,92,1017,615))
cut('yt3','f8mn1q',None,[(930,570,1245,596,'#f9f9f9')]); cut('yt4','rrwx5a',None,[(610,305,820,328,'#f9f9f9')]); cut('yt5','uadntf',None,[(606,414,818,434,'#f9f9f9')])
cut('yt6','p5gewm',(0,0,942,762),[(612,360,838,381,'#f2f2f2')])
cut('nlm1','ict93t',(0,42,1373,847),[(1326,50,1372,96,'#edeefa')]); cut('nlm2','3ow3uv')
# 그림에 쓰는 재료
P='/tmp/early';os.makedirs(P,exist_ok=True)
for n,t,b in(('google','vgdmaj',(200,0,968,768)),('wide','vgdmaj',None),('bing','lmndo5',None),('firefly','agr6ow',None),('leonardo','anra6y',None),('rome','5142ue',(566,25,1089,548)),('dino','v2d5l6',None),('cat','rjgjpz',(420,160,1443,735)),('forest','qrua6i',(241,178,1265,752)),('run','vegw32',(380,370,1268,750)),('meteor','uk7jla',(88,158,794,542))):
    im=g(t);im=im.crop(b) if b else im;im.save(f'{P}/{n}.jpg',quality=93)
cut('dino','v2d5l6')
