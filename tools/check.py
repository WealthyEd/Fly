import json,pathlib
from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parent.parent; OUT=R/'.build'; (OUT/'shots').mkdir(parents=True,exist_ok=True)
with sync_playwright() as p:
    b=p.chromium.launch(); pg=b.new_page(viewport={'width':1440,'height':900}); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    pg.route('http**',lambda r:r.abort())
    heights={}
    for f in sorted((R/'design/boards').glob('*.html')):
        n=f.stem
        w,h=(390,844) if n.startswith('S-') else (1280,900) if n=='Website' else (1440,900)
        pg.set_viewport_size({'width':w,'height':h}); pg.goto(f.as_uri())
        over=pg.evaluate('''()=>{const r=document.body.firstElementChild;const bad=r.scrollHeight-r.clientHeight;let maxb=0;for(const e of r.querySelectorAll('*'))maxb=Math.max(maxb,e.getBoundingClientRect().bottom);return [bad,Math.round(maxb-r.getBoundingClientRect().bottom),document.body.scrollHeight,document.body.scrollWidth]}''')
        if n=='Website': heights['Website']=over[2]
        elif over[0]>1 or over[1]>1: print('OVER',n,over)
        pg.screenshot(path=str(OUT/f'shots/{n}.png'),full_page=(n=='Website'))
    (OUT/'heights.json').write_text(json.dumps(heights)); print(heights)
    # prototype: every hash link resolves, no horizontal scroll, no-JS fallback
    pg.set_viewport_size({'width':390,'height':844}); u=(R/'prototype/fly-app.html').as_uri(); pg.goto(u)
    ids=pg.evaluate("[...document.querySelectorAll('.scr')].map(e=>e.id.slice(2))")
    links=pg.evaluate("[...new Set([...document.querySelectorAll('a[href^=\"#\"]')].map(a=>a.hash.slice(1)))]")
    print('screens',len(ids),'broken links',[l for l in links if l not in ids])
    wide=[];
    for i in ids:
        pg.evaluate(f"location.hash='{i}'"); pg.wait_for_timeout(30)
        if pg.evaluate("document.documentElement.scrollWidth")>390: wide.append(i)
    print('horizontal overflow',wide)
    pg.goto(u+'#home')
    pg.locator('.scr.on a[href="#quote"]').first.click()
    for t in ['Choose bank account','Use this account','Confirm · simulate','Advance demo','Advance demo']:
        pg.locator('.scr.on').get_by_text(t,exact=True).first.click(); pg.wait_for_timeout(50)
    print('flow ends at',pg.evaluate('location.hash'))
    c=b.new_context(java_script_enabled=False,viewport={'width':390,'height':844}); q=c.new_page(); q.route('http**',lambda r:r.abort()); q.goto(u)
    print('noJS visible screens',q.locator('.scr:visible').count()); print('errors',errs); b.close()
