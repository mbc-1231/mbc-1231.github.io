# 그림 자료: python3 capture/early.py <캡처 폴더> 다음에 실행
import os,shutil
from io import BytesIO
from PIL import Image
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));shutil.copy(H+'/draw.html','/tmp/early/draw.html')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path=os.environ.get('CHROME','/usr/bin/google-chrome'));g=b.new_page(viewport=dict(width=1400,height=900));g.goto('file:///tmp/early/draw.html')
    for e in g.query_selector_all('.d'): Image.open(BytesIO(e.screenshot())).convert('RGB').save(f'{H}/../site/units/img/d-{e.get_attribute("id")}.webp',quality=88,method=6)
