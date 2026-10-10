import json,statistics as st,math
import os
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SP=os.path.join(ROOT,'analysis','capital1-cmj-2026-10-08')+os.sep
A=json.load(open(SP+'athletes.json'))
def mins(t):
    hm,ap=t.split(' '); h,m=map(int,hm.split(':')); h=h%12
    return h*60+m
for r in A: r['t']=mins(r['time'])
t0=min(r['t'] for r in A)
def pear(a,b):
    ma,mb=st.mean(a),st.mean(b)
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
for k in ['jh','ppbm','cirel','bm','resid']:
    print(f"r(test minute, {k}) = {pear([r['t'] for r in A],[r[k] for r in A]):+.2f}")
E=[r for r in A if r['t']<mins('8:00 AM')];L=[r for r in A if r['t']>=mins('8:00 AM')]
for nm,g in [('7:25-7:58',E),('8:01-8:20',L)]:
    print(f"{nm} n={len(g)} JH {st.mean([r['jh'] for r in g]):.1f} PP/BM {st.mean([r['ppbm'] for r in g]):.1f} cirel {st.mean([r['cirel'] for r in g]):.2f} bm {st.mean([r['bm'] for r in g]):.1f}")
print("reps distribution:",sorted(set(r['reps'] for r in A)), [(r['first'],r['reps']) for r in A if r['reps']!=3])
