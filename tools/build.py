import json,sys,pathlib
sys.dont_write_bytecode=True; sys.path.insert(0,str(pathlib.Path(__file__).parent))
from common import *; from screens import S; import boards as B
REPO=pathlib.Path(__file__).resolve().parent.parent; OUT=REPO/'.build'; CAN=REPO/'design/canvas'
for d in ['prototype','design/boards','design/assets','design/canvas','motion']: (REPO/d).mkdir(parents=True,exist_ok=True)
def plain(t,body,css='',w='width=device-width, initial-scale=1',js=''):
    return f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="{w}"><title>{t}</title>{FONTS}<style>{BASE}{css}</style></head><body>{body}{js}</body></html>'
def dc(t,body,w,h,css=''):
    safe=body.replace('{{','{ {')
    return f'<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<title>{t}</title>\n<script src="./support.js"></script>\n</head>\n<body>\n<x-dc>\n<helmet>\n{FONTS}\n<style>{BASE}{css}</style>\n</helmet>\n{safe}\n</x-dc>\n<script type="text/x-dc" data-dc-script data-props=\'{{"$preview":{{"width":{w},"height":{h}}}}}\'>\nclass Component extends DCLogic {{ renderVals() {{ return {{}}; }} }}\n</script>\n</body>\n</html>\n'
TABS=[('Home','home'),('Wallet','wallet'),('Move','send'),('Trade','markets'),('You','security')]
def nav(active):
    return f'<nav aria-label="Main" style="display:flex;justify-content:space-between;border-top:1px solid {BO};padding-top:6px;margin-top:auto">'+''.join(f'<a href="#{to}" style="min-width:56px;min-height:44px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:12px;color:{LI if n==active else AL}"><span style="width:18px;height:3px;border-radius:3px;background:{LI if n==active else "transparent"};margin-bottom:5px"></span>{n}</a>' for n,to in TABS)+'</nav>'
SK=f'.sk{{height:12px;border-radius:8px;background:{BO};animation:sk 1.2s ease-in-out infinite alternate}}@keyframes sk{{from{{opacity:.4}}}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important;transition:none!important}}}}'
def screen(i): 
    l,tab,h=S[i]; return h+(nav(tab) if tab else '')

# prototype: every screen is real HTML, so it still renders when scripts are blocked
pcss=SK+f'.scr{{max-width:430px;margin:0 auto;min-height:100dvh;padding:18px 18px calc(14px + env(safe-area-inset-bottom));display:flex;flex-direction:column;gap:14px}}.js .scr{{display:none}}.js .scr.on{{display:flex}}.no{{text-align:center;padding:14px;color:{AL}}}.js .no{{display:none}}.scr+.scr{{border-top:6px solid {SU}}}.js .scr+.scr{{border:0}}#jump{{display:none}}.js #jump{{display:block;max-width:430px;margin:0 auto;padding:10px 18px}}select{{width:100%;min-height:44px;background:{SU};color:{CL};border:1px solid {BO};border-radius:12px;padding:0 10px;font:inherit}}'
opts=''.join(f'<option value="{i}">{S[i][0]}</option>' for i in S)
body='<div class="no">Scripts are off: all screens are listed below.</div>'+f'<div id="jump"><label class="k" for="go">Jump to screen · simulated data</label><select id="go">{opts}</select></div>'+''.join(f'<main class="scr" id="s-{i}" aria-label="{S[i][0]}">{screen(i)}</main>' for i in S)
js='''<script>document.documentElement.classList.add('js');var g=document.getElementById('go'),saved=1250;
function show(){var i=location.hash.slice(1);var e=document.getElementById('s-'+i);if(!e){i='welcome';e=document.getElementById('s-welcome')}document.querySelectorAll('.scr').forEach(function(s){s.classList.toggle('on',s===e)});g.value=i;scrollTo(0,0)}
g.onchange=function(){location.hash=g.value};addEventListener('hashchange',show);
document.querySelector('#s-save .btn').addEventListener('click',function(ev){ev.preventDefault();saved=Math.min(5000,saved+50);var s=document.getElementById('s-save');s.querySelector('.big').textContent='$'+saved.toLocaleString('en-US',{minimumFractionDigits:2});s.querySelector('.big+.mu').textContent='of $5,000 · '+Math.round(saved/50)+'%';s.querySelector('#bar').style.width=(saved/50)+'%';var v=s.querySelectorAll('.line span.m');v[1].textContent=Math.ceil((5000-saved)/250)});show()</script>'''
proto=plain('FLY app prototype — simulated',body,pcss,'width=device-width, initial-scale=1, viewport-fit=cover',js)
(REPO/'prototype/fly-app.html').write_text(proto)

boards={}  # file: (title, body, w, h, page, css)
boards['Identity']=('Identity exploration',B.identity(),1440,1440,'id','')
for k,n in [('A','Territory A board'),('B','Territory B board'),('C','Territory C board')]:
    boards['World'+k]=(n,B.world(k)[0],1440,900,'main','')
boards['Campaign']=('Campaign 001',B.campaign(),1440,1060,'campaign','')
boards['Website']=('Website concept',B.web(),1280,3000,'web','')
boards['Trader']=('FLY Trader desktop',B.trader(),1440,900,'web','')
for i in S:
    boards['S-'+i]=(S[i][0],f'<div style="width:390px;height:844px;box-sizing:border-box;padding:18px;background:{OB};color:{CL};display:flex;flex-direction:column;gap:14px;overflow:hidden">{screen(i)}</div>',390,844,'app',SK)

# illustrations as standalone editable SVG
for k,n in [('A','flight-routes'),('B','liquid-pour'),('C','culture-home')]:
    svg=B.world(k)[1].replace('width="100%"','xmlns="http://www.w3.org/2000/svg" width="800" height="840"')
    if k!='C': svg=svg.replace('aria-label',f'style="background:{OB}" aria-label',1)
    (REPO/f'design/assets/{n}.svg').write_text(svg)
for n,p in [('mark-vector-f',MARK_A),('mark-confluence',MARK_B),('mark-waypoint',B.WAY.replace('currentColor',LI)),('mark-slipstream',B.CHEV)]:
    (REPO/f'design/assets/{n}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" fill="{LI}" role="img" aria-label="{n}">{p}</svg>\n')

heights=json.loads((OUT/'heights.json').read_text()) if (OUT/'heights.json').exists() else {}
pages=[{'id':'main','name':'1 Territories'},{'id':'id','name':'2 Identity'},{'id':'app','name':'3 App screens'},{'id':'web','name':'4 Web + Trader'},{'id':'campaign','name':'5 Campaign'}]
cj={"v":3,"createdOnFiles":{"v":1,"at":"2026-12-27T17:00:00Z"},"title":"FLY Genesis — Creative Sprint 001","launch":{"view":"canvas","page":"main"},"pages":pages,"boards":{"Main.dc.html":{"x":0,"y":0,"w":1440,"h":960,"title":"Three territories","page":"main"}},"order":["Main.dc.html"],"notes":{},"designSystems":[]}
x={'main':1520}; appn=0
for f,(t,body,w,h,page,css) in boards.items():
    if f=='Website': h=heights.get(f,h)
    (REPO/f'design/boards/{f}.html').write_text(plain(t,body,css or SK,'width=device-width, initial-scale=1' if f=='Website' else f'width={w}'))
    (CAN/f'{f}.dc.html').write_text(dc(t,body,w,h,css))
    e={"w":w,"h":h,"title":t,"page":page}
    if page=='app': e.update(x=(appn%7)*470,y=(appn//7)*964); appn+=1
    else: e.update(x=x.get(page,0),y=0); x[page]=x.get(page,0)+w+80
    if f=='Website': e['expand']='fill'
    cj['boards'][f+'.dc.html']=e; cj['order'].append(f+'.dc.html')
(CAN/'canvas.json').write_text(json.dumps(cj,ensure_ascii=False))
(REPO/'design/boards/Main.html').write_text(plain('Three territories',(CAN/'Main.dc.html').read_text().split('</helmet>')[1].split('</x-dc>')[0],'','width=1440'))
print(len(boards),len(S))
