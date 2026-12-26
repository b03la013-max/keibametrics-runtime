import sys; sys.path.insert(0,'/home/claude/keibametrics-runtime')
from research.hq22_20261226 import roles as R
from collections import Counter
dr=[];rows=R.load('/home/claude/work/au/output',dr);print(len(rows),Counter(x[2] for x in dr))
fit=[r for r in rows if r['day']<=R.FIT_END];te=[r for r in rows if r['day']>R.FIT_END]
ab=R.fit_pool(fit);lam=R.fit_lam(fit,ab);la=R.fit_lam(fit,(1,0));print('fit',len(fit),'test',len(te),'pool',ab,'lam',lam,'lamA',la)
P=lambda r:R.pool(r,ab)
print('LL win A %.4f POOL %.4f KRS %.4f'%(R.ll(te,lambda r:r['A']),R.ll(te,P),R.ll(te,lambda r:R.pool(r,(0,1)))))
base=lambda r:r['o3'][0] in r['w']
arms={'RANK_NOEXT':lambda r:r['noext'],'KRS':lambda r:R.top(r['KRS'],9),'A':lambda r:R.top(r['A'],9),'POOL':lambda r:R.top(P(r),9),'MKT':lambda r:R.top(r['MKT'] or r['A'],9)}
for nm,S in(('FIT',fit),('TEST',te)):
  for a,f in arms.items(): print(nm,'W',a,R.cover(S,base,lambda r:r['o3'][0] in f(r)[:len(r['w'])]))
for v in ('NGY','URW','KNZ','OHI','SAG','KOC','SON','KSM','FNB','MIZ'):
  S=[r for r in te if r['key'].startswith(v)]
  if S: c=R.cover(S,base,lambda r:r['o3'][0] in R.top(P(r),len(r['w'])));print(' ',v,c['n'],c['base'],c['cand'],c['rescued'],c['lost'])
# P2 | winner known, same width
def p2f(r): return [h for h in r['p2'] if h!=r['o3'][0]]
def p2krs(r):
  w=r['o3'][0]; d={h:R.krs_ex(r,w,h) for h in r['A'] if h!=w}; return R.top(d,99)
def kex(r,w,h):
  return r['kv']['ex'].get((w,h), r['kv']['ssr'].get(w,(0,0,0))[0]*r['kv']['ssr'].get(h,(0,0,0))[1]*0.5)
R.krs_ex=kex
for a,f in {'KRS_PAIR':p2krs,'A_COND':lambda r:R.top(R.cond(r['A'],r['o3'][:1],la[0]),99),'POOL_COND':lambda r:R.top(R.cond(P(r),r['o3'][:1],lam[0]),99)}.items():
  print('P2|W',a,R.cover(te,lambda r:r['o3'][1] in p2f(r),lambda r:r['o3'][1] in f(r)[:len(p2f(r))]))
  print('  top3',R.cover(te,lambda r:r['o3'][1] in [h for h in r['rank'] if h!=r['o3'][0]][:3],lambda r:r['o3'][1] in f(r)[:3]))
for a,p,L in(('A',lambda r:r['A'],la),('POOL',P,lam)):
  print('P3|pair top3',a,R.cover(te,lambda r:r['o3'][2] in [h for h in r['rank'] if h not in r['o3'][:2]][:3],lambda r:r['o3'][2] in R.top(R.cond(p(r),r['o3'][:2],L[1]),3)))
A={'R54':lambda r:r['r54'],'PRIO_A':lambda r:R.reprioritise(r,r['A'],la),'PRIO_POOL':lambda r:R.reprioritise(r,P(r),lam)}
for nm,S in(('FIT',fit),('TEST',te)):
  for a,f in A.items():
    x=R.pfs(S,f);rw=x.pop('rows');print(nm,a,{k:round(v,2) for k,v in x.items()})
    if a!='R54':
      b=R.pfs(S,A['R54'])['rows'];d=[q[1]-q[0]-(z[1]-z[0]) for q,z in zip(rw,b)];print('   yen/race',sum(d)/len(d),R.day_ci(S,d),'changed',sum(set(map(str,f(r)))!=set(map(str,r['r54'])) for r in S))
