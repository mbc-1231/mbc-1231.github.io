# 실제 Figma 화면에 표시 넣기: python3 capture/figma_web.py (원본: /tmp/fw_*.jpg, 1207x911). 계정 표시는 잘라냄
import os
from PIL import Image,ImageDraw
O=os.path.join(os.path.dirname(os.path.abspath(__file__)),'../site/figma-web/img/')
B={'frame':[(392,857,446,894),(980,425,1173,458)],'box':[(448,857,502,894),(980,230,1173,263),(980,377,1173,410),(980,562,1145,595)],'text':[(560,857,615,894),(980,640,1173,674)],'copy':[(334,493,930,610)],'export':[(312,206,365,222),(978,722,1203,818)]}
for n,bs in B.items():
    i=Image.open(f'/tmp/fw_{n}.jpg').convert('RGB');k=i.width/1207;d=ImageDraw.Draw(i)
    for b in bs: d.rounded_rectangle([v*k for v in b],radius=5*k,outline='#f07a24',width=round(3*k))
    i.crop([int(v*k) for v in(294,130 if n!='export' else 190,1207,905)]).save(O+f'f-{n}.webp',quality=90,method=6)
i=Image.open('/tmp/fw_bar.jpg').convert('RGB');k=i.width/1207;i.crop([int(v*k) for v in(330,848,878,903)]).save(O+'bar.webp',quality=92,method=6);print(i.size)
