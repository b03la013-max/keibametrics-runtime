import sys,pickle,json,numpy as np,lightgbm as lgb
sys.path.insert(0,'/home/claude/keibametrics-runtime')
from research.hq22_20261226 import hist_model as H,hist_live as L,roles as R
root='/home/claude/work/au/output'
P,seen=L.score(H.nar_races('/home/claude/work/nar'),L.december(root),lgb.Booster(model_file='/home/claude/work/h.txt'))
print('runners',seen,'races',len(P))
rows=[r for r in R.load(root) if (r['day'],r['key']) in P and set(r['A'])==set(P[(r['day'],r['key'])]) and r['MKT']]
for r in rows: r['H']=P[(r['day'],r['key'])]
pickle.dump(rows,open('/home/claude/work/rows.pkl','wb'));print(len(rows))
fit=[r for r in rows if r['day']<=R.FIT_END];te=[r for r in rows if r['day']>R.FIT_END]
def mix(r,w):
    v={h:sum(c*np.log(max(r[k][h],1e-6)) for k,c in w.items()) for h in r['A']};m=max(v.values());z=sum(np.exp(x-m) for x in v.values());return {h:np.exp(x-m)/z for h,x in v.items()}
def best(keys):
    from scipy.optimize import minimize
    o=minimize(lambda c:R.ll(fit,lambda r:mix(r,dict(zip(keys,c)))),[1/len(keys)]*len(keys),method='Nelder-Mead');return dict(zip(keys,o.x))
W={'A':{'A':1},'H':{'H':1},'MKT':{'MKT':1},'A+H':best(['A','H']),'A+MKT':best(['A','MKT']),'H+MKT':best(['H','MKT']),'A+H+MKT':best(['A','H','MKT'])}
for nm,S in(('FIT 12/4-16',fit),('TEST 12/17-28',te)):
    b=lambda r:r['o3'][0] in r['w'];print(nm,len(S),'formal W',sum(map(b,S)))
    for k,w in W.items():
        c=R.cover(S,b,lambda r:r['o3'][0] in R.top(mix(r,w),len(r['w'])))
        p2=lambda r:[h for h in r['p2'] if h!=r['o3'][0]]
        s=sum(r['o3'][1] in R.top(R.cond(mix(r,w),r['o3'][:1],.9),len(p2(r))) for r in S)
        t=sum(r['o3'][2] in R.top(R.cond(mix(r,w),r['o3'][:2],.75),3) for r in S)
        print('  %-8s LL %.4f W %d (+%d/-%d) top1 %d P2|W %d (formal %d) P3top3 %d'%(k,R.ll(S,lambda r:mix(r,w)),c['cand'],c['rescued'],c['lost'],sum(r['o3'][0]==R.top(mix(r,w),1)[0] for r in S),s,sum(r['o3'][1] in p2(r) for r in S),t),{a:round(float(x),2) for a,x in w.items()})
    d=[np.log(r['H'][r['o3'][0]])-np.log(r['A'][r['o3'][0]]) for r in S];print('  LL gain H over A',round(np.mean(d),4),R.day_ci(S,d))
    d=[np.log(mix(r,W['H+MKT'])[r['o3'][0]])-np.log(r['MKT'][r['o3'][0]]) for r in S];print('  LL gain H+MKT over MKT',round(np.mean(d),4),R.day_ci(S,d))
