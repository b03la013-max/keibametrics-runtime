import sys,pickle,glob,re,numpy as np,lightgbm as lgb,csv
sys.path.insert(0,'/home/claude/keibametrics-runtime')
from research.hq22_20261226 import hist_model as H,roles as R
from runtime.local_autopilot import stat_model as SM
from runtime.local_autopilot import shadow_measure as sm
pay={};first=True
for f in sorted(glob.glob('/home/claude/work/nar/2026*/*payback.csv')):
    for p in H._csv(f):
        if first: print([k for k in p if '馬単' in k or '三連' in k or '３連' in k][:14]);first=False
        v=H.VENUE.get(p['競馬場'].strip())
        if not v: continue
        d=p['競走年月日'];o={}
        for nm,cs,yk in (('EXACTA',['馬単組番1','馬単組番2'],'馬単払戻金（円）'),('TRIFECTA',['３連単組番馬番%d'%q for q in(1,2,3)],'３連単払戻金（円）'),('TRIO',['３連複組番馬番%d'%q for q in(1,2,3)],'３連複払戻金（円）')):
            n=[H._i(p.get(c)) for c in cs];y=H._i(p.get(yk))
            if y and all(n): o[nm]={'-'.join(map(str,sorted(n) if nm=='TRIO' else n)):y}
        pay[(f'{d[:4]}-{d[4:6]}-{d[6:]}',v,H._i(p['レース番号']))]=o
print(len(pay),list(pay.items())[500])
D=[d for d in pickle.load(open('/home/claude/work/hfeat.pkl','rb')) if d[0]['day']>='2026-07-01']
b=lgb.Booster(model_file='/home/claude/work/h.txt')
rows=[]
for r,x in D:
    o=pay.get((r['day'],r['venue'],r['no'])) or {}
    if not o.get('TRIFECTA') or not o.get('EXACTA'): continue
    p=H.softmax(b.predict(x));hs=[q['no'] for q in r['runners']]
    k=np.array([q['pop'] or 16 for q in r['runners']],float);m=k**-1.35;m/=m.sum()
    rows.append({'day':r['day'],'key':r['venue'],'pay':o,'gone':set(),'hs':hs,'H':p,'POP':m})
def arm(k): return lambda r:SM.tickets(r[k],r['hs'],(.9,.75))
for nm,S in(('7-8月(調整に使用)',[r for r in rows if r['day']<'2026-09-01']),('9-11月(未使用)',[r for r in rows if r['day']>='2026-09-01'])):
    print(nm,len(S))
    res={}
    for k in('POP','H'):
        x=R.pfs(S,arm(k));res[k]=x.pop('rows');print('  ',k,{a:round(v,1) for a,v in x.items()})
        for bt in('EXACTA','TRIFECTA'):
            y=R.pfs(S,lambda r:[t for t in arm(k)(r) if t[0]==bt]);y.pop('rows');print('      ',bt,{a:round(v,1) for a,v in y.items()})
    d=[a[1]-b_[1] for a,b_ in zip(res['H'],res['POP'])];print('   H-POP yen/race %.0f CI90 (%.0f, %.0f)'%(np.mean(d),*R.day_ci(S,d)))
    if nm[0]=='9':
        for v in sorted({r['key'] for r in S}):
            T=[i for i,r in enumerate(S) if r['key']==v];f=lambda q:100*sum(q[i][1] for i in T)/sum(q[i][0] for i in T);print('    ',v,len(T),'H %.1f POP %.1f'%(f(res['H']),f(res['POP'])))
