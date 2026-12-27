import random
OB,LI,CL,AL,SU,BO,DG='#0B0E13','#C7F65D','#F5F7FA','#929BA9','#181E27','#262C35','#F16B79'
FONTS='<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;600;800&family=IBM+Plex+Mono:wght@400;600&family=Space+Grotesk:wght@500;700&family=Instrument+Serif:ital@0;1&display=swap">'
MARK_A='<path d="M14 92 26 34 44 28 32 86Z"/><path d="M26 34 94 10 84 28 40 43Z"/><path d="M36 56 72 44 62 61 33 71Z"/>'
MARK_B='<path d="M20 78C4 62 10 40 34 38c18-2 20-24 38-28 20-4 26 20 14 34-12 14-24 8-30 22-6 18-24 24-36 12Z"/>'
def mark(p=MARK_A,size=48,fill=LI,label='FLY mark'):
    return f'<svg width="{size}" height="{size}" viewBox="0 0 100 100" fill="{fill}" role="img" aria-label="{label}">{p}</svg>'
def word(size=40,color=CL,dot=LI):
    return f'<span style="font-weight:800;font-size:{size}px;letter-spacing:-{size*.07:.1f}px;line-height:1;color:{color}">fly<span style="color:{dot}">.</span></span>'
BASE=f'''*{{box-sizing:border-box}}body{{margin:0;background:{OB};color:{CL};font-family:Geist,Inter,system-ui,sans-serif;font-size:15px;line-height:1.45}}a{{color:inherit;text-decoration:none}}h1,h2,h3,p{{margin:0}}button{{font:inherit;cursor:pointer}}
.m{{font-family:'IBM Plex Mono','Geist Mono',monospace;font-variant-numeric:tabular-nums}}.mu{{color:{AL}}}.li{{color:{LI}}}.k{{font-family:'IBM Plex Mono',monospace;font-size:11px;letter-spacing:.08em;text-transform:uppercase;color:{AL}}}
.row{{display:flex;justify-content:space-between;align-items:center;gap:12px}}.col{{display:flex;flex-direction:column;gap:10px}}.card{{background:{SU};border-radius:18px;padding:14px 16px}}
.line{{display:flex;justify-content:space-between;gap:12px;padding:9px 0;border-bottom:1px solid {BO}}}.line span:first-child{{color:{AL}}}.line span:last-child{{text-align:right}}
.btn{{display:flex;align-items:center;justify-content:center;min-height:50px;border-radius:999px;background:{LI};color:{OB};font-weight:600;border:0;width:100%}}.btn.g{{background:transparent;color:{CL};border:1px solid {BO}}}
.big{{font-size:40px;font-weight:600;letter-spacing:-.5px;line-height:1.1}}.h{{font-size:26px;font-weight:600;letter-spacing:-.8px;line-height:1.15}}
.pill{{display:inline-block;border:1px solid {BO};border-radius:999px;padding:4px 10px;font-size:11px;color:{AL}}}
input{{width:100%;min-height:48px;background:{SU};border:1px solid {BO};border-radius:14px;color:{CL};padding:0 14px;font:inherit}}'''

def path(stage,bad=False):
    """Flight path status: 0 departed,1 in air,2 landed. Shape + words, not colour alone."""
    end=DG if bad else LI
    state='Failed · returned' if bad else ['Submitted','Processing','Completed'][stage]
    x=[14,150,286][stage]; y=[62,20,62][stage]
    names=['Departed','In the air','Returned' if bad else 'Landed']
    s=f'<svg viewBox="0 0 300 112" width="100%" role="img" aria-label="{names[stage]}. Status: {state}"><path d="M14 62Q150-22 286 62" fill="none" stroke="{BO}" stroke-width="2" stroke-dasharray="4 5"/>'
    s+={0:'',1:f'<path d="M14 62Q82 20 150 20" fill="none" stroke="{LI}" stroke-width="3"/>',2:f'<path d="M14 62Q150-22 286 62" fill="none" stroke="{end}" stroke-width="3"/>'}[stage]
    s+=f'<circle cx="14" cy="62" r="5" fill="{CL}"/><circle cx="286" cy="62" r="5" fill="{SU}" stroke="{AL}"/>'
    s+=(f'<path d="M{x-8} {y-8}l16 16M{x+8} {y-8}l-16 16" stroke="{DG}" stroke-width="4"/>' if bad else f'<circle cx="{x}" cy="{y}" r="9" fill="{LI}" stroke="{OB}" stroke-width="3"/>')
    for i,(n,tx,a) in enumerate(zip(names,[2,150,298],['start','middle','end'])):
        s+=f'<text x="{tx}" y="86" text-anchor="{a}" font-size="11" font-family="IBM Plex Mono,monospace" fill="{CL if i==stage else AL}">{n}</text>'
    s+=f'<text x="150" y="108" text-anchor="middle" font-size="12" font-weight="600" font-family="IBM Plex Mono,monospace" fill="{CL}">Status: {state}</text>'
    return s+'</svg>'

def candles(w=340,h=170,n=28,seed=7):
    """Static synthetic candles: drawn at build time, so visible without JavaScript."""
    r=random.Random(seed); p=50; cs=[]
    for i in range(n):
        o=p; c=o+r.uniform(-7,9); cs.append((o,c,max(o,c)+r.uniform(1,6),min(o,c)-r.uniform(1,6))); p=c
    lo=min(c[3] for c in cs); hi=max(c[2] for c in cs); Y=lambda v:8+(hi-v)/(hi-lo)*(h-16); step=w/n
    s=f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Synthetic candlestick chart, demo data">'
    for g in range(1,4): s+=f'<path d="M0 {h*g/4}H{w}" stroke="{BO}" stroke-dasharray="3 4"/>'
    for i,(o,c,hh,l) in enumerate(cs):
        x=i*step+step/2; up=c>=o; col=LI if up else DG; bw=step*.62
        s+=f'<path d="M{x:.1f} {Y(hh):.1f}V{Y(l):.1f}" stroke="{col}"/><rect x="{x-bw/2:.1f}" y="{Y(max(o,c)):.1f}" width="{bw:.1f}" height="{max(2,abs(Y(o)-Y(c))):.1f}" fill="{col if up else OB}" stroke="{col}"/>'
    return s+'</svg>'

def qr():
    r=random.Random(3); s=f'<svg viewBox="0 0 25 25" width="170" height="170" role="img" aria-label="Decorative demo pattern, not a scannable code" style="background:{CL};border-radius:14px;padding:12px">'
    for y in range(25):
        for x in range(25):
            if r.random()<.46 and not (8<x<16 and 10<y<15): s+=f'<rect x="{x}" y="{y}" width="1" height="1" fill="{OB}"/>'
    return s+f'<text x="12.5" y="13.8" text-anchor="middle" font-size="3.6" font-weight="800" fill="{OB}">DEMO</text></svg>'
