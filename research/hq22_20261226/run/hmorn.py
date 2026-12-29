import sys,pickle,numpy as np,lightgbm as lgb
sys.path.insert(0,'/home/claude/keibametrics-runtime')
from research.hq22_20261226 import hist_model as H,hist_live as L,roles as R
from runtime.local_autopilot import stat_model as SM
b=lgb.Booster(model_file='/home/claude/work/h.txt');nar=H.nar_races('/home/claude/work/nar')
P,_=L.score(nar,L.december('/home/claude/work/au/output'),b,L.blind)
rows=pickle.load(open('/home/claude/work/rows.pkl','rb'))
for r in rows:r['HM']=P[(r['day'],r['key'])]
pickle.dump(rows,open('/home/claude/work/rows.pkl','wb'))
for nm,S in(('FIT',[r for r in rows if r['day']<='2026-12-16']),('TEST',[r for r in rows if r['day']>'2026-12-16'])):
  for k in('A','H','HM','MKT'):
    x=R.pfs(S,lambda r:SM.tickets(np.array(list(r[k].values())),list(r[k]),(.9,.75)));x.pop('rows')
    print(nm,k,'LL %.4f W3 %d top1 %d PFS %.1f ex3 %.1f'%(R.ll(S,lambda r:r[k]),sum(r['o3'][0] in R.top(r[k],3) for r in S),sum(r['o3'][0]==R.top(r[k],1)[0] for r in S),x['pfs'],x['pfs_wo3']))
