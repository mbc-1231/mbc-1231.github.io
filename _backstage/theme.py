"""공통 테마 적용: python3 _backstage/theme.py  (저장소 맨 위 폴더에서)
   새로 만들었거나 다시 만든 페이지에만 적용하고, 이미 적용한 파일은 건너뜀.
   색마다 밝은 화면용과 어두운 화면용을 한 쌍(light-dark)으로 바꾸고 theme.css, theme.js를 연결"""
import re,os,subprocess,math
MARK='/* theme:on */'
def h2o(h):
    h=h.lstrip('#');h=''.join(c*2 for c in h) if len(h)<5 else h
    a=h[6:8];r,g,b=[(lambda c:c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4)(int(h[i:i+2],16)/255) for i in(0,2,4)]
    l=(.4122214708*r+.5363325363*g+.0514459929*b)**(1/3);m=(.2119034982*r+.6806995451*g+.1073969566*b)**(1/3);s=(.0883024619*r+.2817188376*g+.6299787005*b)**(1/3)
    L=.2104542553*l+.793617785*m-.0040720468*s;A=1.9779984951*l-2.428592205*m+.4505937099*s;B=.0259040371*l+.7827717662*m-.808675766*s
    return L,math.hypot(A,B),math.degrees(math.atan2(B,A))%360,a
def o2h(L,C,H,a=''):
    for _ in range(60):
        A=C*math.cos(math.radians(H));B=C*math.sin(math.radians(H))
        l=(L+.3963377774*A+.2158037573*B)**3;m=(L-.1055613458*A-.0638541728*B)**3;s=(L-.0894841775*A-1.291485548*B)**3
        v=[4.0767416621*l-3.3077115913*m+.2309699292*s,-1.2684380046*l+2.6097574011*m-.3413193965*s,-.0041960863*l-.7034186147*m+1.707614701*s]
        if all(-.002<=x<=1.002 for x in v):break
        C*=.94
    f=lambda c:round(255*max(0,min(1,12.92*c if c<=.0031308 else 1.055*c**(1/2.4)-.055)))
    return '#'+''.join('%02x'%f(x) for x in v)+a
# 밝은 화면: 청록 회색 계열을 파란 계열로
FIX={'1c2733':'161a23','56616b':'5c6577','dde2e6':'e4e7ee','f2f5f6':'f3f5fa','f6f7f8':'f7f8fb','eaf0f2':'eef2fb','234b63':'2563eb','b9cad2':'bccdf5','aeb8bf':'c3cad8','b98a3c':'2f6feb','eef2f4':'eef2fb'}
def light(h):
    k=h.lstrip('#').lower()
    if k in FIX:return '#'+FIX[k]
    L,C,H,a=h2o(h)
    if 185<=H<=250 and .008<C<.09 and L>.42:return o2h(L,min(.13,C*2.3),262,a)
    return '#'+k
def dark(h,role):
    L,C,H,a=h2o(h)
    if role=='text':
        if L>=.68:return h
        if C<.03:return o2h(.945-.36*max(0,L-.22),min(C,.02),262,a)
        return o2h(.76,min(C,.13),H,a)
    if role=='line':
        if L<.35:return o2h(.62,.02,262,a)
        if L>.7:return o2h(.30+(1-L)*.45,min(C+.015,.05),H if C>.02 else 262,a)
        return h
    # 바탕
    if L>.985:return '#151b24'+a
    if L>.955 and C<.012:return '#10151d'+a
    if L>.6:return o2h(.27+(1-L)*.42,min(C*.75+.012,.07),H if C>.015 else 262,a)
    return h
HEX=re.compile(r'#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})\b(?![\w-])')
VAR={'ink':'text','sub':'text','main':'text','blue':'text','red':'text','c':'c','t':'text','line':'line','m':'line'}
def role(p,v):
    p=p.lower()
    if p.startswith('--'):
        r=VAR.get(p[2:],'bg')
        return ('text' if h2o(v)[0]<.5 else 'bg') if r=='c' else r
    if p in('color','caret-color','text-decoration-color','-webkit-text-fill-color'):return 'text'
    if p.startswith(('border','outline','column-rule','stroke')):return 'line'
    return 'bg'
def pair(h,r):
    if r=='shadow':return h
    if len(h) in(5,9):
        L=h2o(h)[0];return f'light-dark({h},#0d1117e8)' if r=='bg' and L>.9 else h
    if r=='text' and .8<h2o(h)[0]<.97:return o2h(.955,h2o(h)[1]*.5,h2o(h)[2])
    a=light(h);b=dark(a,r);return a if a==b else f'light-dark({a},{b})'
FONT=re.compile(r'''"?Malgun Gothic"?(?:\s*,\s*(?:"[^"]*"|'[^']*'|맑은 고딕|Noto Sans[A-Z a-z]*|Apple SD[A-Z a-z]*))*(?:\s*,\s*sans-serif)?''')
def decls(s):
    def one(m):
        p,v=m[1],m[2]
        if 'url(' in v or 'light-dark' in v or 'shadow' in p:return m[0]
        # 밝은 바탕색만 빛깔을 바꾸므로 그라데이션 글자 등은 그대로 처리
        if p.lower() in('background','background-color'):
            v=re.sub(r'var\(--ink\)','var(--panel)',v)
            v=re.sub(r'var\(--(main|blue|red|c)\)',r'light-dark(var(--\1),oklch(from var(--\1) min(l,.55) calc(c*1.35) h))',v)
        v=HEX.sub(lambda x:pair(x[0],role(p,x[0])),v)
        return p+':'+v
    return re.sub(r'(?<![\w-])(--[\w-]+|[a-zA-Z-]+)\s*:\s*([^;{}]*)',one,s)
def css(s):
    if MARK in s:return s
    out=[];pos=0
    s=s.replace('color-scheme:light','color-scheme:inherit') if False else re.sub(r'color-scheme:light;?','',s)
    s=FONT.sub('var(--sans)',s);s=re.sub(r'Myeongjo,"Nanum Myeongjo","Apple Myungjo",Batang,serif','var(--sans)',s);s=re.sub(r'@font-face\{font-family:Myeongjo[^}]*\}\n?','',s)
    # 선언 묶음({...} 안쪽)만 바꿈
    return re.sub(r'\{([^{}]*)\}',lambda m:'{'+decls(m[1])+'}',s)
def svgattr(tag):
    n=re.match(r'<([\w]+)',tag)[1]
    def f(m):
        if n in('text','tspan') and m[1]=='fill':r='text'
        elif m[1]=='stroke':r='line' if h2o(m[2])[0]>.7 else 'text'
        else:r='bg'
        if m[1]=='stroke' and h2o(m[2])[0]>.985:return m[0]
        return f'{m[1]}="{pair(m[2],r)}"'
    tag=re.sub(r'\b(fill|stroke|stop-color)="(#[0-9a-fA-F]{3,6})"',f,tag)
    return re.sub(r'font-family="Malgun[^"]*"','font-family="Pretendard Variable, Malgun Gothic, sans-serif"',tag)
def html(s,base):
    keep=re.compile(r'(<script\b.*?</script>|<textarea\b.*?</textarea>|<!--.*?-->|<svg class="qr".*?</svg>)',re.S)   # QR은 흰 바탕 그대로
    parts=keep.split(s)
    for i in range(0,len(parts),2):
        t=re.sub(r'(<style[^>]*>)(.*?)(</style>)',lambda m:m[1]+css(m[2])+m[3],parts[i],flags=re.S)
        blocks=re.split(r'(<style[^>]*>.*?</style>)',t,flags=re.S)
        for j in range(0,len(blocks),2):
            def tag(m):
                g=re.sub(r'style="([^"]*)"',lambda x:'style="'+decls(x[1])+'"',m[0]);return svgattr(g)
            blocks[j]=re.sub(r'<[a-zA-Z][^>]*>',tag,blocks[j])
        parts[i]=''.join(blocks)
    # 스크립트가 그리는 카드의 색: --c, --b, --t 값과 묶음 색만 바꿈 (코드 예시는 그대로)
    for i in range(1,len(parts),2):
        if parts[i].startswith('<script'):
            t=re.sub(r'(--[cbt]):(#[0-9a-fA-F]{3,6})(?=[;"])',lambda m:m[1]+':'+pair(m[2],role(m[1],m[2])),parts[i])
            parts[i]=re.sub(r'"#234b63", ?"#eaf0f2"','"'+pair('#234b63','text')+'","'+pair('#eaf0f2','bg')+'"',t)
    s=''.join(parts)
    s=re.sub(r'<link rel="stylesheet" href="(?:\.\./)*coding\.css">','',s)
    link=f'<script src="{base}theme.js"></script><script src="{base}site-search.js"></script><link rel="stylesheet" href="{base}fonts/pretendard.css"><link rel="stylesheet" href="{base}theme.css">'
    return s.replace('</head>',link+'\n</head>',1)
SKIP={'theme.css','coding.css','fonts/pretendard.css'}
if __name__=='__main__':
    fs=subprocess.check_output(['git','-c','core.quotepath=off','ls-files','-co','--exclude-standard'],text=True).split('\n')
    for f in fs:
        if not f or f.startswith('_backstage/') or f in SKIP or not os.path.exists(f):continue
        if f.endswith('.css'):
            s=open(f).read()
            if MARK in s:continue
            open(f,'w').write(MARK+'\n'+css(s));print('css ',f)
        elif f.endswith('.html'):
            s=open(f).read()
            if 'theme.js' in s or 'class="top"' not in s:continue   # 실습 예시 화면은 그대로
            open(f,'w').write(html(s,'../'*f.count('/')));print('html',f)
