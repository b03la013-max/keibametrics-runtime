# number of points: same ordered ticket list, first N. Formal order = R54 list as delivered order; H = by probability
import sys,pickle,numpy as np
sys.path.insert(0,'/home/claude/keibametrics-runtime')
exec(open('/home/claude/work/hbig.py').read().split("def arm(k)")[0].replace("print(","(lambda *a,**k:None)("))
from research.hq22_20261226 import roles as R
from runtime.local_autopilot import stat_model as SM
S=[r for r in rows if r['day']>='2026-09-01'];V=[r for r in rows if r['day']<'2026-09-01']
def tk(r,k,n):
    ex,tri=SM.orders(r[k],.9,.75);h=r['hs']
    ne=round(n*.3);return [('EXACTA',[h[i] for i in x[1:]]) for x in ex[:ne]]+[('TRIFECTA',[h[i] for i in x[1:]]) for x in tri[:n-ne]]
for nm,T in(('7-8',V),('9-11',S)):
    print(nm,len(T))
    for n in(5,10,20,30,60):
        o=[]
        for k in('H','POP'):
            x=R.pfs(T,lambda r:tk(r,k,n));rw=x.pop('rows');o.append((k,round(x['pfs'],1),round(x['pfs_wo3'],1),x['hit']))
            if k=='H':
                v=np.array([[a,b] for a,b in rw]);rg=np.random.default_rng(1);bs=[(lambda q:100*q[:,1].sum()/q[:,0].sum())(v[rg.integers(0,len(v),len(v))]) for _ in range(1000)];ci=np.percentile(bs,[5,95]).round(1)
        print('  ',n,o,'H CI90',ci)
