import json, math, statistics as st
import os
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SP=os.path.join(ROOT,'analysis','capital1-cmj-2026-10-08')+os.sep
A=json.load(open(SP+'athletes.json')); S=json.load(open(SP+'squad.json'))
for r in A: r['last']=r['name'].split()[-1]
FOCUS={
'Coronel':"Squad leader on both output measures. Hold plyometric volume; her ceiling now moves through absolute strength, not more jump work.",
'Cepada':"The most complete profile on the plate: elite output and elite early force. Use her trace as the squad reference.",
'Pepito':"Highest jump per kilogram, smallest absolute power pool. Lean mass and absolute strength so net play is not force-limited.",
'Doromal':"Complete profile. Maintain, and re-check early force mid-season; rate is the quality that fades first under match load.",
'Santos':"Output is high, the first 100 ms is not. Short-contact rate work: drop jumps, snap-downs, stiffness drills.",
'Ronquillo':"Force is there; transfer sits 1.1 cm under expectation. Review takeoff mechanics before adding load.",
'Gaston':"Largest absolute power in the squad at 72.4 kg. Protect that with early-force work rather than more volume.",
'Abbu':"Rate is a genuine strength. The next 3 cm come from raising relative power with heavy strength work.",
'Belen':"Elite early force, mid-pack output. Heavy bilateral strength and loaded jumps.",
'Gandler':"Rate of force development is the single limiter. She will be late on fast block transitions until it moves.",
'Adorador':"Best force-to-height transfer in the squad at the heaviest body mass. Strength per kilogram is the lever.",
'Galdones':"Best early force in the squad by a clear margin, capped by strength relative to 74.7 kg. Heavy lower-body block.",
'Niegos':"Both qualities sit below squad mean. Base strength first, rate work second.",
'Jorvina':"Braking was inconsistent across two trials. Re-test with video before writing a programme for her.",
'Jimenez':"Jump height is mass-limited, not technique-limited. Strength per kilogram.",
'Nuique':"Rate is good, the output pool is small. Strength and power, not more jump volume.",
'Madrigal':"Both qualities low per kilogram. Full strength base block.",
'Nunag':"Lowest early force in the squad. Start with braking and isometric strength; hold high-volume jumping.",
'Nabor':"Mechanics are consistent; the output ceiling is the limiter. Strength base, then re-test.",
'Maraguinot':"Produces normal early force, then loses it. Screen knee and ankle before any jump loading.",
}
BANDC={'Elite':'b-el','High':'b-hi','Competitive':'b-co','Developing':'b-de','Priority':'b-pr'}
ARCHC={'Complete / Fast-Elastic':'a1','Power-Dominant, Slow Start':'a2','Rate-Dominant, Output-Capped':'a3','Global Development':'a4'}
def f(v,d=1): return f"{v:.{d}f}"
def zs(v): return f"{v:+.2f}"

# ---------- CHART 1: ranked jump height ----------
rows=sorted(A,key=lambda r:-r['jh'])
W,ROW,BH=720,25,13; PL,PR=132,636; TOP=34
H=TOP+len(rows)*ROW+30
x0,xmax=PL,PR; JMAX=42
def sx(v): return x0+(v/JMAX)*(xmax-x0)
BANDFILL={'Elite':'var(--s700)','High':'var(--s550)','Competitive':'var(--s450)','Developing':'var(--s350)','Priority':'var(--s250)'}
c1=[f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="Jump height ranked, 20 athletes" class="chart">']
for t in [0,10,20,30,40]:
    c1.append(f'<line x1="{sx(t):.1f}" y1="{TOP-12}" x2="{sx(t):.1f}" y2="{H-26}" stroke="var(--grid)" stroke-width="1"/>')
    c1.append(f'<text x="{sx(t):.1f}" y="{H-12}" class="tick" text-anchor="middle">{t}</text>')
mline=sx(S['jh']['mean'])
c1.append(f'<line x1="{mline:.1f}" y1="{TOP-18}" x2="{mline:.1f}" y2="{H-26}" stroke="var(--ink-muted)" stroke-width="1" stroke-dasharray="3 3"/>')
c1.append(f'<text x="{mline:.1f}" y="{TOP-24}" class="tick" text-anchor="middle">squad mean {f(S["jh"]["mean"])}</text>')
for i,r in enumerate(rows):
    y=TOP+i*ROW; yb=y+(ROW-BH)/2
    x1=sx(r['jh']); fill=BANDFILL[r['b_jh']]
    c1.append(f'<text x="{PL-10}" y="{yb+10}" class="rowlab" text-anchor="end">{r["last"]}</text>')
    c1.append(f'<path d="M{x0},{yb:.1f} H{x1-4:.1f} a4,4 0 0 1 4,4 V{yb+BH-4:.1f} a4,4 0 0 1 -4,4 H{x0} Z" fill="{fill}" class="hv" '
      f'data-tip="{r["name"]} &middot; {f(r["jh"])} cm &middot; z {zs(r["z_jh"])} &middot; {r["b_jh"]}"/>')
    c1.append(f'<text x="{x1+7:.1f}" y="{yb+10}" class="val">{f(r["jh"])}</text>')
c1.append(f'<text x="{x0}" y="{TOP-24}" class="axttl">cm</text>')
c1.append('</svg>')
CH1='\n'.join(c1)

# ---------- CHART 2: archetype quadrant ----------
W2,H2=720,520; L,R,T,B=62,690,34,460
XMIN,XMAX=36.0,60.0; YMIN,YMAX=0.55,1.62
def qx(v): return L+(v-XMIN)/(XMAX-XMIN)*(R-L)
def qy(v): return B-(v-YMIN)/(YMAX-YMIN)*(B-T)
mx,my=S['ppbm']['mean'],S['cirel']['mean']
c2=[f'<svg viewBox="0 0 {W2} {H2}" role="img" aria-label="Relative peak power against relative early impulse, 20 athletes" class="chart">']
c2.append(f'<rect x="{L}" y="{T}" width="{R-L}" height="{B-T}" fill="var(--quad)"/>')
for v in [40,45,50,55,60]:
    c2.append(f'<line x1="{qx(v):.1f}" y1="{T}" x2="{qx(v):.1f}" y2="{B}" stroke="var(--grid)"/>')
    c2.append(f'<text x="{qx(v):.1f}" y="{B+18}" class="tick" text-anchor="middle">{v}</text>')
for v in [0.6,0.8,1.0,1.2,1.4,1.6]:
    c2.append(f'<line x1="{L}" y1="{qy(v):.1f}" x2="{R}" y2="{qy(v):.1f}" stroke="var(--grid)"/>')
    c2.append(f'<text x="{L-8}" y="{qy(v)+4:.1f}" class="tick" text-anchor="end">{v:.1f}</text>')
c2.append(f'<line x1="{qx(mx):.1f}" y1="{T}" x2="{qx(mx):.1f}" y2="{B}" stroke="var(--ink-muted)" stroke-dasharray="3 3"/>')
c2.append(f'<line x1="{L}" y1="{qy(my):.1f}" x2="{R}" y2="{qy(my):.1f}" stroke="var(--ink-muted)" stroke-dasharray="3 3"/>')
QL=[('Rate-dominant, output-capped',L+12,T+22,'start'),('Complete / fast-elastic',R-12,T+22,'end'),
    ('Global development',L+12,B-12,'start'),('Power-dominant, slow start',R-12,B-12,'end')]
for txt,x,y,an in QL: c2.append(f'<text x="{x}" y="{y}" class="quadlab" text-anchor="{an}">{txt}</text>')
# manual label offsets to avoid collisions
OFF={'Coronel':(8,-9),'Cepada':(8,4),'Pepito':(-8,-9),'Doromal':(8,-9),'Santos':(8,4),'Ronquillo':(-8,4),
 'Gaston':(8,-9),'Abbu':(-8,-9),'Belen':(8,-9),'Gandler':(8,4),'Adorador':(8,4),'Galdones':(8,-9),
 'Niegos':(8,-9),'Jorvina':(8,4),'Jimenez':(-8,4),'Nuique':(-8,-9),'Madrigal':(-8,-9),'Nunag':(8,-9),
 'Nabor':(-8,4),'Maraguinot':(8,-9)}
for r in A:
    X,Y=qx(r['ppbm']),qy(r['cirel'])
    c2.append(f'<circle cx="{X:.1f}" cy="{Y:.1f}" r="6" fill="var(--s450)" stroke="var(--surface)" stroke-width="2" class="hv" '
      f'data-tip="{r["name"]} &middot; {f(r["ppbm"])} W/kg &middot; {f(r["cirel"],2)} N&middot;s/kg &middot; {r["arch"]}"/>')
    dx,dy=OFF[r['last']]; an='start' if dx>0 else 'end'
    c2.append(f'<text x="{X+dx:.1f}" y="{Y+dy:.1f}" class="ptlab" text-anchor="{an}">{r["last"]}</text>')
c2.append(f'<text x="{(L+R)/2:.0f}" y="{B+42}" class="axttl" text-anchor="middle">Peak power per kilogram (W/kg)</text>')
c2.append(f'<text transform="translate(16,{(T+B)/2:.0f}) rotate(-90)" class="axttl" text-anchor="middle">Concentric impulse, first 100 ms (N&#183;s/kg)</text>')
c2.append('</svg>')
CH2='\n'.join(c2)

# ---------- CHART 3: transfer residual ----------
rr=sorted(A,key=lambda r:r['resid'])
W3,ROW3,BH3=720,24,12; PL3=132; ZERO=370; SCALE=40.0  # px per cm
H3=30+len(rr)*ROW3+28
c3=[f'<svg viewBox="0 0 {W3} {H3}" role="img" aria-label="Jump height above or below the height predicted by relative power" class="chart">']
for t in [-5,-4,-3,-2,-1,0,1,2,3]:
    x=ZERO+t*SCALE
    c3.append(f'<line x1="{x:.1f}" y1="18" x2="{x:.1f}" y2="{H3-24}" stroke="{"var(--axis)" if t==0 else "var(--grid)"}"/>')
    c3.append(f'<text x="{x:.1f}" y="{H3-8}" class="tick" text-anchor="middle">{t:+d}</text>' if t else f'<text x="{x:.1f}" y="{H3-8}" class="tick" text-anchor="middle">0</text>')
for i,r in enumerate(rr):
    y=30+i*ROW3; yb=y+(ROW3-BH3)/2; d=r['resid']; x1=ZERO+d*SCALE
    neg=d<0; fill='var(--crit)' if d<-2 else 'var(--s450)'
    if neg:
        c3.append(f'<path d="M{ZERO},{yb:.1f} H{x1+4:.1f} a4,4 0 0 0 -4,4 V{yb+BH3-4:.1f} a4,4 0 0 0 4,4 H{ZERO} Z" fill="{fill}" class="hv" data-tip="{r["name"]} &middot; {d:+.2f} cm vs predicted &middot; {d/1.77:+.2f} SD"/>')
        c3.append(f'<text x="{x1-7:.1f}" y="{yb+10}" class="val" text-anchor="end">{d:+.1f}</text>')
    else:
        c3.append(f'<path d="M{ZERO},{yb:.1f} H{x1-4:.1f} a4,4 0 0 1 4,4 V{yb+BH3-4:.1f} a4,4 0 0 1 -4,4 H{ZERO} Z" fill="{fill}" class="hv" data-tip="{r["name"]} &middot; {d:+.2f} cm vs predicted &middot; {d/1.77:+.2f} SD"/>')
        c3.append(f'<text x="{x1+7:.1f}" y="{yb+10}" class="val">{d:+.1f}</text>')
    c3.append(f'<text x="{PL3-10}" y="{yb+10}" class="rowlab" text-anchor="end">{r["last"]}</text>')
c3.append(f'<text x="{ZERO}" y="14" class="axttl" text-anchor="middle">cm above or below predicted</text>')
c3.append('</svg>')
CH3='\n'.join(c3)

# ---------- cards ----------
def zbar(z):
    p=max(-3,min(3,z)); left=(p+3)/6*100
    return f'<span class="zt"><i style="left:{left:.1f}%"></i></span>'
cards=[]
for r in sorted(A,key=lambda q:-q['jh']):
    m=[('Jump height',f(r['jh'])+' cm',r['z_jh'],r['b_jh']),
       ('Peak power / BM',f(r['ppbm'])+' W/kg',r['z_ppbm'],r['b_ppbm']),
       ('Conc. impulse @100 ms',f(r['cirel'],2)+' N&middot;s/kg',r['z_cirel'],r['b_cirel']),
       ('Peak power',f'{r["pp"]:.0f} W',r['z_pp'],None)]
    mr=''.join(f'<div class="mrow"><span class="mname">{n}</span><span class="mval">{v}</span>{zbar(z)}'
               f'<span class="mz">{zs(z)}</span>{f"<span class=\"chip {BANDC[b]}\">{b}</span>" if b else "<span class=\"chip chip-n\">&mdash;</span>"}</div>'
               for n,v,z,b in m)
    cards.append(f'''<article class="card">
<header><h3>{r['name']}</h3><p class="cmeta">{f(r['bm'],1)} kg &middot; {r['time'].replace(' AM',' AM')} &middot; {r['reps']} reps</p>
<span class="arch {ARCHC[r['arch']]}">{r['arch']}</span></header>
<div class="metrics">{mr}</div>
<p class="focus"><span>Focus</span>{FOCUS[r['last']]}</p></article>''')
CARDS='\n'.join(cards)

# ---------- table ----------
trows=''.join(f'<tr><td class="nm">{r["name"]}</td><td>{f(r["bm"],2)}</td><td>{f(r["jh"])}</td><td>{zs(r["z_jh"])}</td>'
  f'<td>{r["pp"]:.0f}</td><td>{f(r["ppbm"])}</td><td>{zs(r["z_ppbm"])}</td><td>{f(r["ci"])}</td><td>{f(r["cirel"],2)}</td>'
  f'<td>{zs(r["z_cirel"])}</td><td>{f(r["cipct"])}</td><td>{f(r["v"],2)}</td><td>{f(r["mom"])}</td><td>{r["resid"]:+.2f}</td></tr>'
  for r in sorted(A,key=lambda q:-q['jh']))
# archetype groups
from collections import defaultdict
G=defaultdict(list)
for r in A: G[r['arch']].append(r)
GTXT={'Complete / Fast-Elastic':"Output and early force both above squad mean. Training goal is to hold the rate while raising the absolute force pool. These are the athletes who can absorb volume.",
'Power-Dominant, Slow Start':"Power ceiling is fine; the first 100 ms is slow. They get there, but late. Short-contact plyometrics, drop jumps and stiffness work, not more loaded jumping.",
'Rate-Dominant, Output-Capped':"Early force is a real strength and the output ceiling is the brake. Heavy bilateral strength. More jump volume will not move these two.",
'Global Development':"Both qualities below squad mean. Build the strength base before any rate work. Four of these seven also carry the squad's highest body mass, so relative power is the first target."}
GROUPS=''
for k in ['Complete / Fast-Elastic','Power-Dominant, Slow Start','Rate-Dominant, Output-Capped','Global Development']:
    g=sorted(G[k],key=lambda r:-r['jh'])
    names=', '.join(r['name'] for r in g)
    GROUPS+=f'''<div class="grp"><div class="ghead"><span class="arch {ARCHC[k]}">{k}</span><span class="gn">{len(g)} athletes</span></div>
<p class="gnames">{names}</p><p class="gtxt">{GTXT[k]}</p></div>'''
open(SP+'parts.json','w').write(json.dumps(dict(CH1=CH1,CH2=CH2,CH3=CH3,CARDS=CARDS,TROWS=trows,GROUPS=GROUPS)))
print("ok",len(CH1),len(CH2),len(CH3),len(CARDS))
