import json,statistics as st,math
import os
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SP=os.path.join(ROOT,'analysis','capital1-cmj-2026-10-08')+os.sep
A=json.load(open(SP+'athletes.json'))
def mn(g,k): return st.mean([r[k] for r in g])
L=[r for r in A if r['bm']<66]; H=[r for r in A if r['bm']>=70]; M=[r for r in A if 66<=r['bm']<70]
for nm,g in [('<66kg',L),('66-70kg',M),('>=70kg',H)]:
    print(f"{nm:8s} n={len(g):2d}  bm {mn(g,'bm'):5.1f}  JH {mn(g,'jh'):5.1f}  PP {mn(g,'pp'):6.0f}  PP/BM {mn(g,'ppbm'):5.1f}  CI100 {mn(g,'ci'):5.1f}  rel {mn(g,'cirel'):4.2f}  mom {mn(g,'mom'):5.1f}")
# regression JH ~ PP/BM, residuals
x=[r['ppbm'] for r in A]; y=[r['jh'] for r in A]
mx,my=st.mean(x),st.mean(y)
b=sum((a-mx)*(c-my) for a,c in zip(x,y))/sum((a-mx)**2 for a in x); a0=my-b*mx
sd=st.stdev([c-(a0+b*a) for a,c in zip(x,y)])
print(f"\nJH = {a0:.2f} + {b:.3f} * PP/BM   (resid SD {sd:.2f} cm)")
print("\nTRANSFER RESIDUAL (actual - expected JH from relative power):")
for r in sorted(A,key=lambda q:(q['jh']-(a0+b*q['ppbm']))):
    e=a0+b*r['ppbm']; d=r['jh']-e
    r['resid']=d
    print(f"{r['name'][:28]:29s} JH {r['jh']:4.1f}  exp {e:4.1f}  resid {d:+5.2f} cm ({d/sd:+.2f} SD)  ci% {r['cipct']:4.1f}")
json.dump(A,open(SP+'athletes.json','w'),indent=1)
# squad totals / spreads
print("\nJH spread: top3 mean %.1f vs bottom3 mean %.1f = %.1f cm gap"%(
 st.mean(sorted([r['jh'] for r in A])[-3:]),st.mean(sorted([r['jh'] for r in A])[:3]),
 st.mean(sorted([r['jh'] for r in A])[-3:])-st.mean(sorted([r['jh'] for r in A])[:3])))
print("n at/below 28cm:",sum(1 for r in A if r['jh']<28))
print("n with cirel<1.00:",sum(1 for r in A if r['cirel']<1.00))
print("n with ppbm<45:",sum(1 for r in A if r['ppbm']<45))
