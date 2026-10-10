import csv,math,json,statistics as st
import os
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SP=os.path.join(ROOT,'analysis','capital1-cmj-2026-10-08')+os.sep
SRC=os.path.join(ROOT,'data','raw','forcedecks-cmj-capital1-2026-10-08.csv')
raw=[]
with open(SRC,encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        raw.append(dict(name=r['Name'].strip(),time=r['Time'],reps=int(r['Reps']),
            bm=float(r['BW [KG]']),jh=float(r['Jump Height (Imp-Mom) [cm] ']),
            pp=float(r['Peak Power [W] ']),ppbm=float(r['Peak Power / BM [W/kg] ']),
            ci=float(r['Concentric Impulse-100ms [N s] '])))
# Jorvina tested twice; 8:08 trial = 2 reps, CI-100ms 26.5 N.s (>3 SD below squad mean) -> technical fault, excluded
A=[r for r in raw if not (r['name'].startswith('Rachel') and r['time']=='8:08 AM')]
excl=[r for r in raw if (r['name'].startswith('Rachel') and r['time']=='8:08 AM')]
for r in A:
    r['v']=math.sqrt(2*9.81*r['jh']/100); r['mom']=r['bm']*r['v']
    r['cirel']=r['ci']/r['bm']; r['cipct']=100*r['ci']/r['mom']
    r['first']=r['name'].split()[0]
def stats(k):
    v=[r[k] for r in A]; return dict(mean=st.mean(v),sd=st.stdev(v),min=min(v),max=max(v),
        med=st.median(v),cv=100*st.stdev(v)/st.mean(v))
KEYS=['bm','jh','pp','ppbm','ci','cirel','cipct','mom']
S={k:stats(k) for k in KEYS}
for r in A:
    for k in KEYS: r['z_'+k]=(r[k]-S[k]['mean'])/S[k]['sd']
    for k in KEYS:
        r['p_'+k]=100*sum(1 for q in A if q[k]<r[k])/ (len(A)-1)
BANDS={'jh':[(38,'Elite'),(33,'High'),(28,'Competitive'),(23,'Developing'),(0,'Priority')],
       'ppbm':[(55,'Elite'),(50,'High'),(45,'Competitive'),(40,'Developing'),(0,'Priority')],
       'cirel':[(1.40,'Elite'),(1.20,'High'),(1.00,'Competitive'),(0.85,'Developing'),(0,'Priority')]}
def band(k,v):
    for t,n in BANDS[k]:
        if v>=t: return n
for r in A:
    for k in BANDS: r['b_'+k]=band(k,r[k])
# archetype on relative power (output ceiling) x relative early impulse (rate)
mp,mc=S['ppbm']['mean'],S['cirel']['mean']
for r in A:
    hp,hc=r['ppbm']>=mp,r['cirel']>=mc
    r['arch']=('Complete / Fast-Elastic' if hp and hc else
               'Power-Dominant, Slow Start' if hp and not hc else
               'Rate-Dominant, Output-Capped' if hc and not hp else
               'Global Development')
print("EXCLUDED:",excl)
print("\n=== SQUAD DESCRIPTIVES (n=%d) ==="%len(A))
for k in KEYS:
    s=S[k];print(f"{k:6s} mean {s['mean']:7.2f}  sd {s['sd']:6.2f}  cv {s['cv']:5.1f}%  med {s['med']:7.2f}  range {s['min']:.2f}-{s['max']:.2f}")
print("\n=== PROFILE ===")
for r in sorted(A,key=lambda x:-x['jh']):
    print(f"{r['name'][:28]:29s} bm{r['bm']:5.1f} | JH {r['jh']:4.1f} z{r['z_jh']:+5.2f} {r['b_jh']:11s}| PP {r['pp']:4.0f} | PP/BM {r['ppbm']:4.1f} z{r['z_ppbm']:+5.2f} {r['b_ppbm']:11s}| CI100 {r['ci']:5.1f} rel {r['cirel']:4.2f} z{r['z_cirel']:+5.2f} {r['b_cirel']:11s}| ci% {r['cipct']:4.1f} | {r['arch']}")
print("\n=== ARCHETYPE COUNTS ===")
from collections import Counter
for k,v in Counter(r['arch'] for r in A).items(): print(f"{v:2d}  {k}")
print("\n=== BAND COUNTS ===")
for k in BANDS:
    print(k,dict(Counter(r['b_'+k] for r in A)))
# correlations
def pear(a,b):
    ma,mb=st.mean(a),st.mean(b)
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
print("\n=== RELATIONSHIPS ===")
for x,y in [('bm','ppbm'),('bm','jh'),('cirel','jh'),('ppbm','jh'),('ci','bm'),('cipct','jh'),('bm','pp'),('pp','jh')]:
    print(f"r({x},{y}) = {pear([r[x] for r in A],[r[y] for r in A]):+.2f}")
json.dump(A,open(SP+'athletes.json','w'),indent=1)
json.dump(S,open(SP+'squad.json','w'),indent=1)
