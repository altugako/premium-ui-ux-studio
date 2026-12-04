import argparse, os, json, shutil
from pathlib import Path
from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright
p=argparse.ArgumentParser(); p.add_argument('url',nargs='?'); p.add_argument('--html',help='Self-contained trusted local HTML fixture'); p.add_argument('--reference'); p.add_argument('--out',default='qa-output'); p.add_argument('--width',type=int,default=390); p.add_argument('--height',type=int,default=844); p.add_argument('--browser',default=os.getenv('CHROMIUM_PATH') or shutil.which('chromium')); a=p.parse_args()
if bool(a.url)==bool(a.html): p.error('Provide exactly one URL or --html')
out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw:
    opts={'executable_path':a.browser} if a.browser else {}
    browser=pw.chromium.launch(**opts)
    page=browser.new_page(viewport={'width':a.width,'height':a.height},device_scale_factor=1,reduced_motion='reduce')
    if a.html: page.set_content(Path(a.html).read_text(encoding='utf-8'),wait_until='load')
    else: page.goto(a.url,wait_until='load')
    page.evaluate('document.fonts.ready'); page.evaluate('Promise.all(Array.from(document.images, i => i.decode().catch(() => null)))')
    page.screenshot(path=str(out/'actual.png'),animations='disabled'); browser.close()
result={'viewport':[a.width,a.height],'actual':str(out/'actual.png'),'baseline_approved':False}
if a.reference:
    ref=Image.open(a.reference).convert('RGB'); actual=Image.open(out/'actual.png').convert('RGB')
    if ref.size!=actual.size: raise SystemExit('Reference dimensions differ; comparison blocked')
    diff=ImageChops.difference(ref,actual); diff.save(out/'diff.png'); changed=sum(px!=(0,0,0) for px in diff.getdata()); result['exact_changed_pixel_percent']=100*changed/(ref.width*ref.height)
    Image.blend(ref,actual,.5).save(out/'overlay.png')
(out/'result.json').write_text(json.dumps(result,indent=2)); print(json.dumps(result))
