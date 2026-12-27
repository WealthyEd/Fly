from common import *
from screens import S
def T(x,y,t,size=14,fill=CL,extra=''): return f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" {extra}>{t}</text>'
MONO='font-family="IBM Plex Mono,monospace"'
def board(w,h,inner,bg=OB,pad=48,gap=24,fg=CL): return f'<div style="width:{w}px;height:{h}px;box-sizing:border-box;padding:{pad}px;background:{bg};color:{fg};display:flex;flex-direction:column;gap:{gap}px;overflow:hidden">{inner}</div>'
def tile(inner,h=240,bg=SU,fg=CL,cap=None,extra=''):
    c=f'<div class="k">{cap}</div>' if cap else ''
    return f'<div style="background:{bg};color:{fg};border-radius:20px;padding:20px;min-height:{h}px;display:flex;flex-direction:column;justify-content:space-between;gap:14px;{extra}">{c}{inner}</div>'
def grid(n,*c,gap=20,cols=None): return f'<div style="display:grid;grid-template-columns:{cols or f"repeat({n},minmax(0,1fr))"};gap:{gap}px">{"".join(c)}</div>'
def title(t,sub): return f'<div class="row" style="align-items:flex-end"><h1 style="font-size:48px;letter-spacing:-2px;line-height:1">{t}</h1><div class="k">{sub}</div></div>'
def center(x): return f'<div style="flex:1;display:flex;align-items:center;justify-content:center">{x}</div>'
def icon(inner,bg,size=120): return f'<div style="width:{size}px;height:{size}px;border-radius:{size*.23:.0f}px;background:{bg};display:grid;place-items:center;border:1px solid {BO}">{inner}</div>'
WAY='<circle cx="18" cy="82" r="9"/><path d="M18 82C22 40 46 22 84 18" fill="none" stroke="currentColor" stroke-width="12" stroke-linecap="round"/><path d="M62 8 92 16 80 44Z"/>'
CHEV='<path d="M10 58 90 8 74 30 22 62Z"/><path d="M14 80 70 46 56 66 30 82Z"/><path d="M20 96 48 80 38 96Z"/>'
def waym(s,c): return mark(WAY,s,c,'Waypoint mark').replace('<svg ',f'<svg style="color:{c}" ')

def identity():
    concepts=[('A1 · Vector F — exploratory lead',mark(size=130),'Three strokes of one wing. Reads as F and as climb.'),
      ('A2 · Waypoint',waym(130,LI),'Origin, route, arrival. Clear idea, but close to map icons.'),
      ('A3 · Slipstream',mark(CHEV,130),'Speed layers. Energetic, weak below 24px.'),
      ('B · Confluence',mark(MARK_B,130),'Two pools becoming one. Soft, ownable, less “F”.'),
      ('C · Lift dot',f'<span style="position:relative;font-weight:800;font-size:96px;letter-spacing:-7px;line-height:1">fly<span style="position:absolute;right:-30px;top:4px;width:22px;height:22px;border-radius:50%;background:{LI}"></span></span>','The full stop takes off. Wordmark-only system.'),
      ('0 · Baseline paper dart',f'<svg width="140" height="120" viewBox="50 20 150 145" role="img" aria-label="Original exploratory mark"><path d="M65 115 188 27 147 155 122 98Z" fill="{LI}"/><path d="M122 98 188 27 103 81Z" fill="#E7FFB4"/></svg>','Kept for comparison. Resembles generic “send” icons.')]
    cards=[tile(center(m)+f'<p class="mu">{d}</p>',260,cap=n) for n,m,d in concepts]
    sizes=''.join(f'<div style="text-align:center">{mark(size=s)}<div class="k">{s}px</div></div>' for s in (16,24,32,64))
    lock=f'<div style="display:flex;align-items:center;gap:14px">{mark(size=62)}{word(64,dot=LI)}</div>'
    constr=f'<svg viewBox="0 0 100 100" width="170" height="170" role="img" aria-label="Construction grid"><g stroke="{BO}" stroke-width=".4">'+''.join(f'<path d="M{i} 0V100M0 {i}H100"/>' for i in range(0,101,10))+f'</g><g fill="{LI}" opacity=".9">{MARK_A}</g><path d="M14 92 44 28M36 100 94 10" stroke="{CL}" stroke-width=".5" stroke-dasharray="2 2"/></svg>'
    icons=grid(3,icon(mark(size=80),OB),icon(mark(size=80,fill=OB),LI),icon(mark(size=80,fill=OB),CL))
    sw=''.join(f'<div style="background:{c};color:{f};border:1px solid {BO};border-radius:14px;height:150px;padding:12px;display:flex;flex-direction:column;justify-content:flex-end"><b>{n}</b><span class="m" style="font-size:12px">{c}</span></div>' for n,c,f in [('Obsidian',OB,CL),('Flight Lime',LI,OB),('Cloud',CL,OB),('Altitude',AL,OB),('Elevated',SU,CL),('Alert',DG,OB)])
    typ=f'<div style="font-size:64px;font-weight:800;letter-spacing:-3px;line-height:1">Geist says it.</div><div class="m" style="font-size:28px">₦298,450.00 · IBM Plex Mono counts it.</div><p class="mu">Display 800 / Headline 600 / Body 400 15px / Data mono tabular. Both are still candidates.</p>'
    return board(1440,1440,title('Identity exploration','Six marks · none approved')+grid(3,*cards)+grid(3,tile(lock+f'<div style="display:flex;gap:28px;align-items:flex-end">{sizes}</div>',260,cap='Lockup + small sizes'),tile(center(constr),260,cap='Construction grid · 100 units'),tile(icons,260,cap='App icon'))+f'<div class="k">Palette · baseline preserved</div>'+grid(6,sw,gap=12)+tile(typ,180,cap='Typography'))

def phone(inner,bg=OB,fg=CL,extra=''): return f'<div style="width:300px;height:600px;border-radius:40px;border:6px solid {BO};background:{bg};color:{fg};padding:22px 18px;display:flex;flex-direction:column;gap:14px;overflow:hidden;flex:none;{extra}">{inner}</div>'
def grid_bg(): return f'<g stroke="{BO}" fill="none">'+''.join(f'<path d="M0 {y}H400"/>' for y in range(0,600,50))+''.join(f'<path d="M{x} 0V600"/>' for x in range(0,401,50))+'</g>'

def world(k):
    if k=='A':
        ui=phone(f'<div class="row">{mark(size=26)}<span class="pill">DEMO</span></div><div class="k">Flight FLY-0042</div><div class="h">In the air.</div><div class="card">{path(1)}</div><div class="big m">₦298,450</div><div class="mu">to Demo Bank •• 0000</div>'+''.join(f'<div class="line"><span>{a}</span><span class="m">{b}</span></div>' for a,b in [('09:14','USDC converted'),('09:15','Sent to bank'),('—','Landing')]))
        ill=f'<svg viewBox="0 0 400 420" width="100%" role="img" aria-label="Route network from Lagos">{grid_bg()}'+''.join(f'<path d="M70 340Q{(70+x)/2-40} {y-30} {x} {y}" fill="none" stroke="{LI}" stroke-width="2" stroke-dasharray="5 6"/><circle cx="{x}" cy="{y}" r="6" fill="{CL}"/>'+T(x-16,y-14,n,13,AL,MONO) for x,y,n in [(330,70,'LDN'),(120,100,'NYC'),(350,230,'DXB'),(300,370,'NBO')])+f'<circle cx="70" cy="340" r="11" fill="{LI}"/>'+T(50,372,'LOS',15,CL,MONO)+'</svg>'
        poster=f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between"><div class="m" style="font-size:13px">LDN → LOS · SIMULATED</div><div style="font-size:88px;font-weight:800;letter-spacing:-5px;line-height:.9">Landed.</div>{path(2).replace(LI,OB).replace(CL,OB).replace(AL,OB).replace(SU,LI)}<div class="row">{word(36,OB,OB)}<b>Money moves with you.</b></div></div>'
        meta=('A · Flight Systems','Directional precision. The path is the product.',mark(size=72),'Geist / IBM Plex Mono','Motion: linear paths, ease-out landings. 600–900ms.')
    elif k=='B':
        ui=phone(f'<div class="row">{mark(MARK_B,28)}<span class="pill">DEMO</span></div><div class="h">Your pools</div><svg viewBox="0 0 260 300" width="100%" role="img" aria-label="Three separate balance pools"><circle cx="100" cy="95" r="92" fill="{LI}"/><circle cx="196" cy="206" r="62" fill="{CL}"/><circle cx="72" cy="244" r="50" fill="none" stroke="{LI}" stroke-width="2"/><g text-anchor="middle" font-family="Space Grotesk,sans-serif" font-weight="700">'+T(100,92,'3,400',34,OB)+T(100,116,'USDC · wallet',12,OB)+T(196,204,'₦450k',22,OB)+T(196,224,'cash',12,OB)+T(72,242,'$1,250',17)+T(72,261,'goal',12,AL)+f'</g></svg><a class="btn">Pour into Naira</a><p class="mu" style="font-size:12px">Pool sizes are illustrative, not to scale. Pools never merge until you confirm.</p>')
        ill=f'<svg viewBox="0 0 400 420" width="100%" role="img" aria-label="Liquid forms pouring between currencies"><path d="M0 120C90 40 170 210 260 130S380 60 400 110V0H0Z" fill="{LI}"/><path d="M0 420V320c70-70 140 50 230-10s130-40 170-80v190Z" fill="{CL}"/><circle cx="190" cy="215" r="36" fill="{LI}"/><circle cx="214" cy="272" r="17" fill="{LI}"/>'+T(24,48,'$',44,OB,'font-weight="700"')+T(330,396,'₦',56,OB,'font-weight="700"')+'</svg>'
        poster=f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between"><div class="row">{mark(MARK_B,40,OB)}<span class="m">CONCEPT</span></div><div style="font-family:Space Grotesk,sans-serif;font-weight:700;font-size:62px;line-height:.95;letter-spacing:-3px">Dollars in.<br>Naira out.<br>No mystery.</div><b>See the rate and fees before you pour.</b></div>'
        meta=('B · Liquid Capital','Fluid exchange. Conversion you can see.',mark(MARK_B,72),'Space Grotesk / Geist','Motion: morphing blobs, spring settle. Heavier on low-end phones.')
    else:
        ui=phone(f'<div class="row" style="border-bottom:2px solid {OB};padding-bottom:8px">{word(30,OB,OB)}<span class="m" style="font-size:11px">SUNDAY · DEMO</span></div><div style="font-family:Instrument Serif,serif;font-size:40px;line-height:1">Good morning. Your money had a quiet night.</div><div style="border-top:1px solid {OB};padding-top:8px"><div class="m" style="font-size:11px">NAIRA, CASH</div><div style="font-family:Instrument Serif,serif;font-size:46px">₦450,000</div></div><div style="border-top:1px solid {OB};padding-top:8px"><div class="m" style="font-size:11px">USDC, WALLET</div><div style="font-family:Instrument Serif,serif;font-size:46px">3,400.00</div></div><div style="background:{LI};padding:14px;border-radius:6px"><b>A place of my own</b><br>Chapter 1 of 4 · $1,250</div>',CL,OB)
        ill=f'<svg viewBox="0 0 400 420" width="100%" role="img" aria-label="Poster illustration: a home under a rising sun"><rect width="400" height="420" fill="{CL}"/><circle cx="270" cy="130" r="92" fill="{LI}"/><path d="M60 420V240L180 150 300 240V420Z" fill="{OB}"/><rect x="150" y="300" width="60" height="120" fill="{LI}"/><rect x="92" y="268" width="38" height="38" fill="{CL}"/><rect x="232" y="268" width="38" height="38" fill="{CL}"/>'+T(24,52,'No. 01 — HOME',14,OB,MONO)+'</svg>'
        poster=f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between"><div class="m" style="font-size:12px;border-bottom:2px solid {OB};padding-bottom:8px">THE FLY PAPER · ISSUE 01</div><div style="font-family:Instrument Serif,serif;font-size:70px;line-height:.92">The <em>soft life</em> has a savings plan.</div>{word(40,OB,OB)}</div>'
        meta=('C · Financial Culture','Editorial and lifestyle. Money has a life.',f'<span style="font-weight:800;font-size:64px;letter-spacing:-4px">fly<span class="li">.</span></span>','Instrument Serif / Geist','Motion: page turns, type set line by line.')
    n,sub,logo,ty,mo=meta
    pbg={'A':LI,'B':LI,'C':CL}[k]
    body=grid(3,
        f'<div class="col" style="gap:16px">{tile(center(logo),200,cap="Logo")}{tile(grid(2,icon(logo if k!="C" else word(44),OB,104),icon({"A":mark(size=68,fill=OB),"B":mark(MARK_B,68,OB),"C":word(44,OB,OB)}[k],LI,104)),150,cap="App icon")}{tile(f"<b>{ty}</b><p class=mu>{mo}</p>",120,cap="Type + motion")}</div>',
        f'<div style="display:flex;justify-content:center">{ui}</div>',
        f'<div style="background:{pbg};color:{OB};border-radius:8px;padding:28px;height:612px;display:flex;flex-direction:column">{poster}</div>',
        cols='360px 340px minmax(0,1fr)')
    return board(1440,900,title(n,sub)+body+f'<p class="k">Simulated data. Exploratory identity, not cleared trademarks.</p>')+'', ill

def campaign():
    ills={k:world(k)[1] for k in 'ABC'}
    def post(bg,fg,top,head,art,foot,serif=False):
        f='font-family:Instrument Serif,serif;font-weight:400;' if serif else 'font-weight:800;letter-spacing:-2.5px;'
        return f'<div style="background:{bg};color:{fg};height:860px;padding:24px;border-radius:6px;display:flex;flex-direction:column;justify-content:space-between;gap:16px;border:1px solid {BO}"><div class="m" style="font-size:12px">{top}</div><div style="{f}font-size:54px;line-height:.96">{head}</div>{art}<div class="row">{word(34,fg,fg)}<span style="font-size:13px;text-align:right">{foot}</span></div></div>'
    boarding=f'<div style="background:{CL};color:{OB};border-radius:18px;padding:18px" class="col"><div class="row m"><b style="font-size:34px">LDN</b><span>✈</span><b style="font-size:34px">LOS</b></div><div style="border-top:2px dashed {OB}"></div><div class="row m"><span>£120.00 sent</span><span>DEMO</span></div></div>'
    return board(1440,1060,title('Campaign 001 — Money moves with you','Out-of-home + social concepts')+grid(4,
        post(LI,OB,'LAGOS · 07:42','Mum’s rent has landed.',ills['A'].replace(LI,'#0B0E13_').replace(BO,'#9BC23F').replace(CL,OB).replace(AL,OB).replace('#0B0E13_',OB),'Fictional scenario'),
        post(OB,CL,'KNOW WHERE IT IS','Departed.<br>In the air.<br><span class="li">Landed.</span>',boarding,'One path for every transfer'),
        post(CL,OB,'THE FLY PAPER','Earned <em>anywhere.</em> Spent at home.',ills['C'],'Concept campaign',True),
        post(SU,CL,'FLY TRADER · PRACTICE','Practise before you risk it.',candles(280,300,18),'Virtual money. Trading carries risk.')))

def web():
    def sec(x,bg=OB,fg=CL): return f'<section style="background:{bg};color:{fg};padding:72px 6%"><div style="max-width:1100px;margin:0 auto" class="col">{x}</div></section>'
    wrap=lambda *a:'<div style="display:flex;flex-wrap:wrap;gap:24px">'+''.join(f'<div style="flex:1 1 280px;min-width:0">{x}</div>' for x in a)+'</div>'
    H='font-size:clamp(36px,6vw,64px);font-weight:800;letter-spacing:-.045em;line-height:1'
    nav=f'<div class="row" style="padding:20px 6%;flex-wrap:wrap"><span style="display:flex;gap:10px;align-items:center">{mark(size=32)}{word(32)}</span><span class="mu">Wallet · Move · Save · Trader</span><span class="pill">Concept — not a live service</span></div>'
    hero=sec(wrap(f'<div class="col" style="gap:22px"><h1 style="font-size:clamp(48px,8vw,104px);font-weight:800;letter-spacing:-.055em;line-height:.94">Money moves<br><span class="li">with you.</span></h1><p class="mu" style="font-size:19px;max-width:440px">Receive from abroad, keep it, convert it or send it on. See where it is the whole way.</p><div style="max-width:260px"><a class="btn" href="#how">See how it flies</a></div></div>',f'<div class="card" style="padding:28px"><div class="k">Demo flight FLY-0042</div><div class="big m">₦298,450.00</div>{path(2)}<div class="line"><span>You converted</span><span class="m">200.00 USDC</span></div><div class="line"><span>Demo rate, not live</span><span class="m">₦1,500.00</span></div><div class="line"><span>Fees</span><span class="m">₦1,550.00</span></div></div>'))
    how=sec(f'<div id="how" style="{H}">Three states. No guessing.</div>'+wrap(*[f'<div class="card">{path(i)}<p class="mu">{t}</p></div>' for i,t in enumerate(['Your money has left, and we say when.','Waiting on a network or bank? You see which.','Receipt with rate, fees and reference. If it bounces, it says Returned.'])]),SU)
    prod=sec(f'<div style="{H}">Four places for money.<br>Never blended.</div>'+wrap(*[f'<div style="border-top:4px solid {OB};padding-top:14px"><h3 style="font-size:28px">{a}</h3><p>{b}</p></div>' for a,b in [('Cash','Naira and dollars, held by partners (proposed).'),('Wallet','Digital assets. Not a bank deposit.'),('Save','Goals with a path. Needs an eligible product.'),('Trader','Practice money first. Separate from all the rest.')]]),LI,OB)
    tr=sec(f'<div style="{H}">FLY Trader.</div><p class="mu">Charts, a demo order ticket that states your possible loss first, and a journal.</p><div class="card">{candles(1000,300,60,11)}</div>')
    end=sec(f'<div style="{H}">A studio concept, est. 2027.</div><p class="mu">FLY is not a bank, broker or payment service. All figures are simulated. Availability, partners and licences are not established.</p>',SU)
    return nav+hero+how+prod+tr+end

def trader():
    col=lambda x,w: f'<div class="card col" style="{w};min-height:0">{x}</div>'
    watch=col('<div class="k">Watchlist · synthetic</div>'+''.join(f'<div class="line"><span>{a}</span><span class="m">{b}</span></div>' for a,b in [('XAU/USD','2,400.00'),('EUR/USD','1.1000'),('GBP/USD','1.2500'),('BTC/USD','60,000'),('US500','5,000.0')])+'<div class="k">Practice balance</div><div class="big m">$10,000</div><p class="mu">Virtual money</p>','width:250px')
    chart=col(f'<div class="row"><span class="h">XAU/USD <span class="m">2,400.00</span></span><span class="pill">SIMULATED · 1H</span></div>{candles(760,470,54,5)}<div class="row mu m"><span>Entry 2,400.00</span><span>Stop 2,380.00</span><span>Target 2,440.00</span></div>','flex:1')
    order=col('<div class="k">Demo order</div><div class="h">Risk first.</div><div class="big m">−$20.00</div><p class="mu">most you plan to lose · 0.2%</p>'+''.join(f'<div class="line"><span>{a}</span><span class="m">{b}</span></div>' for a,b in [('Size','1 oz'),('Stop','2,380.00'),('Target','2,440.00'),('Reward','$40.00')])+'<input aria-label="Reason" placeholder="Why this trade?"><a class="btn">▲ Buy demo</a><a class="btn g">▼ Sell demo</a><p class="mu" style="font-size:12px">No broker connected. A real stop can fill worse than set.</p>','width:300px')
    return board(1440,900,f'<div class="row"><span style="display:flex;gap:10px;align-items:center">{mark(size=30)}<b style="font-size:20px">FLY Trader</b></span><span class="mu">Markets · Chart · Journal · Academy</span><span class="pill">PRACTICE MODE</span></div><div style="display:flex;gap:16px;flex:1;min-height:0">{watch}{chart}{order}</div><div class="card row"><span><b>Journal</b> <span class="mu">· “Retest of support” — open</span></span><span class="mu">Contextual AI: “Your stop is 0.8% from entry.”</span></div>',pad=24,gap=16)
