import subprocess,time,os,sys,nbformat as nf,re
from steps import *
from playwright.sync_api import sync_playwright
L='/home/claude/lab/';S=L+'shots/'
for k,cs in NB.items(): nf.write(nf.v4.new_notebook(cells=[nf.v4.new_code_cell(c) for c in cs],metadata={'kernelspec':{'name':'python3','display_name':'Python 3','language':'python'}}),L+f'nb/{k}.ipynb')
env=dict(os.environ,PYTHONWARNINGS='ignore',PATH=L+'v/bin:'+os.environ['PATH'])
for k in NB: subprocess.run([L+'v/bin/jupyter','nbconvert','--to','notebook','--execute','--inplace',L+f'nb/{k}.ipynb'],env=env,check=True,capture_output=True)
open(L+'web/market.svg','w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 150"><rect width="260" height="150" rx="14" fill="#dff1e3"/><path d="M30 60h200l-14-34H44z" fill="#e4572e"/><path d="M70 60V26M110 60V26M150 60V26M190 60V26" stroke="#fff" stroke-width="12"/><rect x="42" y="92" width="176" height="42" rx="6" fill="#b8793c"/><g fill="#6bb35a"><circle cx="72" cy="88" r="17"/><circle cx="108" cy="88" r="17"/></g><g fill="#d8343f"><circle cx="150" cy="90" r="12"/><circle cx="174" cy="90" r="12"/><circle cx="198" cy="90" r="12"/></g></svg>')
page=lambda b,c='':f'<!DOCTYPE html><meta charset="utf-8"><style>{c}</style>{b}'
W={'html1':page(H.split('\n')[0]),'html2':page(H),'html3':page(HI),'css1':page(H),'css2':page(H,C1),'css3':page(H,C2),'js1':page(J),'js2':page(J2)}
for k,v in W.items(): open(L+f'web/{k}.html','w').write(v)
open(L+'api.py','w').write(API);open(L+'nb/app.py','w').write(ST)
wrap=open(L+'api_run.py','w');wrap.write('''from api import app
from fastapi.staticfiles import StaticFiles
from fastapi.openapi.docs import get_swagger_ui_html
app.mount('/s',StaticFiles(directory='/home/claude/lab/package'))
app.router.routes=[r for r in app.router.routes if getattr(r,'path','')!='/docs']
@app.get('/docs',include_in_schema=False)
def d(): return get_swagger_ui_html(openapi_url='/openapi.json',title='물가 API',swagger_js_url='/s/swagger-ui-bundle.js',swagger_css_url='/s/swagger-ui.css')
''');wrap.close()
ps=[subprocess.Popen(c,cwd=d,env=env,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL) for c,d in (
 ([L+'v/bin/jupyter','lab','--no-browser','--port=8899','--allow-root','--ServerApp.token=','--ServerApp.root_dir='+L+'nb'],L),
 ([L+'v/bin/uvicorn','api_run:app','--port','8898'],L),
 ([L+'v/bin/streamlit','run','app.py','--server.headless','true','--server.port','8897','--browser.gatherUsageStats','false'],L+'nb'))]
try:
  time.sleep(9)
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome')
    x=b.new_context(viewport={'width':620,'height':420},device_scale_factor=2,locale='ko-KR');g=x.new_page()
    for k in W:
        g.goto(f'file://{L}web/{k}.html')
        if k=='js1': g.screenshot(path=S+'js0.png',clip=dict(x=0,y=0,width=620,height=150));g.click('#btn')
        if k=='js2': g.fill('#n','4');g.click('#btn')
        h={'html1':90,'html2':205,'html3':375,'css1':205,'css2':205,'css3':290}.get(k,150)
        g.screenshot(path=S+k+'.png',clip=dict(x=0,y=0,width=620,height=h))
    x=b.new_context(viewport={'width':1180,'height':1500},device_scale_factor=1.6,locale='ko-KR');g=x.new_page()
    for k,cs in NB.items():
        g.goto(f'http://127.0.0.1:8899/lab/tree/{k}.ipynb?reset');g.wait_for_selector('.jp-Notebook .jp-Cell',timeout=60000);g.wait_for_timeout(2500)
        if k=='pandas-load':
            g.set_viewport_size({'width':1180,'height':760});g.wait_for_timeout(600);g.screenshot(path=S+'lab-full.png');g.keyboard.press('Control+b')
        g.set_viewport_size({'width':900,'height':1500});g.wait_for_timeout(900)
        if g.locator('#jp-left-stack').is_visible(): g.keyboard.press('Control+b');g.wait_for_timeout(900)
        c=g.locator('.jp-Notebook .jp-Cell')
        for i in range(len(cs)): c.nth(i).screenshot(path=S+f'{k}{i+1}.png')
    g.set_viewport_size({'width':1000,'height':900})
    g.goto('http://127.0.0.1:8898/price/'+'배추');g.screenshot(path=S+'api1.png',clip=dict(x=0,y=0,width=620,height=110))
    g.goto('http://127.0.0.1:8898/docs');g.wait_for_selector('.opblock',timeout=30000);g.wait_for_timeout(500);g.screenshot(path=S+'api2.png',clip=dict(x=0,y=0,width=1000,height=420))
    g.click('.opblock-summary');g.click('.try-out__btn');g.fill('.parameters input','사과');g.click('.execute');g.wait_for_timeout(1200);g.set_viewport_size({'width':1000,'height':1700});g.wait_for_timeout(300);q=g.locator('.opblock').first.bounding_box();t=g.locator('.btn-group').first.bounding_box();y=g.locator('.live-responses-table').first.bounding_box();g.screenshot(path=S+'api3.png',clip=dict(x=q['x'],y=q['y'],width=q['width'],height=t['y']+t['height']-q['y']+12));g.screenshot(path=S+'api4.png',clip=dict(x=y['x'],y=y['y']-4,width=y['width'],height=min(y['height']+8,230)));g.set_viewport_size({'width':1000,'height':900})
    g.goto('http://127.0.0.1:8897');g.wait_for_selector('[data-testid=stDataFrame]',timeout=60000);g.wait_for_timeout(3000);g.screenshot(path=S+'st1.png')
    g.locator('[data-testid=stSelectbox] input, [data-testid=stSelectbox] [role=combobox], [data-testid=stSelectbox] button').first.click();g.wait_for_timeout(600);g.screenshot(path=S+'st2.png',clip=dict(x=100,y=60,width=800,height=400));g.keyboard.press('ArrowDown');g.keyboard.press('Enter');g.wait_for_timeout(2500);g.screenshot(path=S+'st3.png')
finally:
  for q in ps: q.terminate()
