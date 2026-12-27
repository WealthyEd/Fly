import pathlib,subprocess,sys
sys.dont_write_bytecode=True; sys.path.insert(0,str(pathlib.Path(__file__).parent)); from common import *
R=pathlib.Path(__file__).resolve().parent.parent; B=R/'.build'
def a(n,d,dur,ease='cubic-bezier(.2,.8,.2,1)',fill='both'): return f'animation:{n} {dur}s {ease} {d}s {fill}'
def scene(s,e,inner):  # visible from s to e seconds on a 12s timeline
    p=lambda t:max(0,min(100,t/12*100)); k=f'sc{int(s*10)}'
    a0 = '' if s==0 else f'0%,{p(s):.2f}%{{opacity:0}}'
    end = '100%{opacity:1}' if e>=12 else f'{p(e-.35):.2f}%{{opacity:1}}{p(e):.2f}%,100%{{opacity:0}}'
    return f'<style>@keyframes {k}{{{a0}{p(s+(.3 if s else 0)):.2f}%{{opacity:1}}{end}}}</style><section style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;align-items:center;gap:36px;padding:60px;text-align:center;animation:{k} 12s linear both">{inner}</section>'
strokes=['M14 92 26 34 44 28 32 86Z','M26 34 94 10 84 28 40 43Z','M36 56 72 44 62 61 33 71Z']
logo=f'<svg width="330" height="330" viewBox="0 0 100 100" fill="{LI}">'+''.join(f'<path d="{d}" style="{a("fly",.2+i*.18,.8)}"/>' for i,d in enumerate(strokes))+'</svg>'
P='M60 260Q300 -40 540 260'
def lab(t,s,d,e): return f'<div style="position:absolute;left:0;right:0;top:0;font-size:64px;font-weight:800;letter-spacing:-3px;opacity:0;animation:blink {e-d}s linear {d}s">{t}<div class="m mu" style="font-size:22px;letter-spacing:0;font-weight:400">Status: {s}</div></div>'
flight=f'<div class="m mu" style="font-size:22px">FLIGHT FLY-0042 · SIMULATED</div><div style="position:relative;height:120px;width:600px">{lab("Departed.","Submitted",4.4,5.8)}{lab("In the air.","Processing",5.8,7.4)}<div style="position:absolute;left:0;right:0;top:0;font-size:64px;font-weight:800;letter-spacing:-3px;{a("in",7.4,.4)}">Landed.<div class="m mu" style="font-size:22px;letter-spacing:0;font-weight:400">Status: Completed</div></div></div><svg width="600" height="320" viewBox="0 0 600 320"><path d="{P}" fill="none" stroke="{BO}" stroke-width="4" stroke-dasharray="10 12"/><path d="{P}" pathLength="100" fill="none" stroke="{LI}" stroke-width="7" stroke-dasharray="100" style="{a("draw",4.4,3,"cubic-bezier(.45,0,.2,1)")}"/><circle cx="60" cy="260" r="12" fill="{CL}"/><circle cx="540" cy="260" r="12" fill="{AL}"/><circle r="20" fill="{LI}" style="offset-path:path(\'{P}\');{a("go",4.4,3,"cubic-bezier(.45,0,.2,1)")}"/><circle cx="540" cy="260" r="22" fill="none" stroke="{LI}" stroke-width="4" style="transform-origin:540px 260px;opacity:0;{a("ping",7.4,.8,fill="forwards")}"/><g class="m" fill="{AL}" font-size="20" text-anchor="middle"><text x="60" y="302">USDC</text><text x="540" y="302">NAIRA</text></g></svg><div class="m" style="font-size:72px;{a("in",7.6,.6)}">₦298,450</div>'
body=(f'<div id="stage" style="position:relative;width:720px;height:900px;overflow:hidden;background:{OB};transform-origin:top left">'
 +scene(0,2.4,logo+f'<div style="{a("in",1,.6)}">{word(120)}</div>')
 +scene(2.4,4.4,f'<div style="font-size:110px;font-weight:800;letter-spacing:-6px;line-height:.95"><div style="{a("in",2.6,.6)}">Money</div><div style="{a("in",2.8,.6)}">moves</div><div class="li" style="{a("in",3.1,.6)}">with you.</div></div>')
 +scene(4.4,9.4,flight)
 +scene(9.4,12,f'<div style="display:flex;gap:20px;align-items:center">{mark(size=130)}{word(130)}</div><div style="font-size:34px">Money moves with you.</div><div class="m mu" style="font-size:20px">STUDIO CONCEPT · EST. 2027</div>')+'</div>')
css='''body{display:flex;flex-direction:column;align-items:center}
@keyframes fly{from{transform:translate(-60px,50px);opacity:0}to{transform:none;opacity:1}}
@keyframes in{from{transform:translateY(30px);opacity:0}to{transform:none;opacity:1}}
@keyframes draw{from{stroke-dashoffset:100}to{stroke-dashoffset:0}}
@keyframes go{from{offset-distance:0%}to{offset-distance:100%}}
@keyframes ping{0%{opacity:1;transform:scale(1)}100%{opacity:0;transform:scale(2.6)}}
@keyframes blink{0%{opacity:0}10%,90%{opacity:1}100%{opacity:0}}
@media(prefers-reduced-motion:reduce){#stage section{animation:none!important;display:none!important}#stage section:last-of-type{display:flex!important;opacity:1}}'''
js='<script>function fit(){var s=document.getElementById("stage"),k=Math.min(innerWidth/720,(innerHeight-60)/900,1);s.style.transform="scale("+k+")";s.style.marginBottom=(900*k-900)+"px";s.style.marginRight=s.style.marginLeft=(720*k-720)/2+"px"}addEventListener("resize",fit);fit();document.getElementById("re").onclick=function(){document.getAnimations().forEach(function(x){x.currentTime=0;x.play()})}</script>'
page=f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>FLY motion 001 — Every transfer is a flight</title>{FONTS}<style>{BASE}{css}</style></head><body>{body}<button id="re" class="btn g" style="width:200px;min-height:44px">Replay</button>{js}</body></html>'
(R/'motion/fly-motion.html').write_text(page)
if '--render' in sys.argv:
    from playwright.sync_api import sync_playwright
    F=B/'frames'; F.mkdir(parents=True,exist_ok=True); (B/'shots').mkdir(exist_ok=True)
    with sync_playwright() as p:
        b=p.chromium.launch(); pg=b.new_page(viewport={'width':720,'height':960}); pg.route('http**',lambda r:r.abort())
        pg.goto((R/'motion/fly-motion.html').as_uri())
        fp=pathlib.Path('/mnt/skills/examples/canvas-design/canvas-fonts/GeistMono-Regular.ttf')
        if fp.exists(): pg.add_style_tag(content='@font-face{font-family:"IBM Plex Mono";src:url(data:font/ttf;base64,'+__import__('base64').b64encode(fp.read_bytes()).decode()+')}')
        pg.evaluate("document.getElementById('stage').style.cssText+=';transform:none;margin:0';document.getElementById('re').remove();document.body.style.display='block';document.getAnimations().forEach(a=>a.pause())")
        for i in range(288):
            pg.evaluate(f"document.getAnimations().forEach(a=>a.currentTime={i*1000/24})")
            pg.screenshot(path=str(F/f'{i:04d}.png'),clip={'x':0,'y':0,'width':720,'height':900})
        b.close()
    subprocess.run(['ffmpeg','-v','error','-y','-framerate','24','-i',str(F/'%04d.png'),'-c:v','libx264','-pix_fmt','yuv420p','-crf','20','-movflags','+faststart',str(R/'motion/fly-motion-001.mp4')],check=True)
    subprocess.run(['ffmpeg','-v','error','-y','-i',str(R/'motion/fly-motion-001.mp4'),'-vf','fps=1,scale=240:-1,tile=6x2','-frames:v','1',str(B/'shots/m.png')],check=True)
