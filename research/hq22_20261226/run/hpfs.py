import sys,pickle,numpy as np
sys.path.insert(0,'/home/claude/keibametrics-runtime')
from research.hq22_20261226 import roles as R
from runtime.local_autopilot import stat_model as SM
rows=pickle.load(open('/home/claude/work/rows.pkl','rb'))
fit=[r for r in rows if r['day']<=R.FIT_END];te=[r for r in rows if r['day']>R.FIT_END]
def mix(r,w):
    hs=list(r['A']);v=np.array([sum(c*np.log(max(r[k][h],1e-6)) for k,c in w.items()) for h in hs]);v=np.exp(v-v.max());return hs,v/v.sum()
HM={'H':.67,'MKT':.46};L=(.9,.75)
def top60(w):
    def f(r): hs,p=mix(r,w);return SM.tickets(p,hs,L)
    return f
def value(w,th,pmin=0.0):
    def f(r):
        hs,p=mix(r,w);_,q=mix(r,{'MKT':1})
        ex,tri=SM.orders(p,*L);qe={x[1:]:x[0] for x in SM.orders(q,*L)[0]};qt={x[1:]:x[0] for x in SM.orders(q,*L)[1]}
        def pick(a,qq,n):
            g=[x for x in a if x[0]/qq[x[1:]]>=th];s=set(g);return (g+[x for x in a if x not in s])[:n]
        nt=min(len(tri),60-min(len(ex),18));ne=min(len(ex),60-nt)
        return [('EXACTA',[hs[i] for i in x[1:]]) for x in pick(ex,qe,ne)]+[('TRIFECTA',[hs[i] for i in x[1:]]) for x in pick(tri,qt,nt)]
    return f
def prio(w):
    def f(r): hs,p=mix(r,w);return R.reprioritise(r,dict(zip(hs,p)),L)
    return f
arms={'R54 正式base':lambda r:r['r54'],'A 確率順':top60({'A':1}),'MKT 確率順':top60({'MKT':1}),'H 確率順':top60({'H':1}),'H+MKT 確率順':top60(HM),
 'H+MKT 比1.1':value(HM,1.1),'H+MKT 比1.25':value(HM,1.25),'H+MKT 比1.5':value(HM,1.5),'正式候補をH+MKT順':prio(HM)}
for nm,S in(('FIT',fit),('TEST',te)):
    base=R.pfs(S,arms['R54 正式base'])['rows'];print(nm,len(S))
    for a,f in arms.items():
        x=R.pfs(S,f);rw=x.pop('rows');d=[q[1]-q[0]-(z[1]-z[0]) for q,z in zip(rw,base)];ci=R.day_ci(S,d)
        print('  %-16s PFS %.1f ex3 %.1f hit %d black %d net/race %+.0f (%.0f..%.0f)'%(a,x['pfs'],x['pfs_wo3'],x['hit'],x['black'],sum(d)/len(d),*ci))
