import sys,json; sys.path.insert(0,'/home/claude/keibametrics-runtime')
from research.hq22_20261226 import roles as R, compare as C
from runtime.local_autopilot import formal_mix as fm
root='/home/claude/work/au/output';rows=R.load(root)
for r in rows: r['s']=json.load(open(f"{root}/{r['day']}/formal/{r['key']}.summary.json"))
fit=[r for r in rows if r['day']<=R.FIT_END];te=[r for r in rows if r['day']>R.FIT_END]
la=(0.9,0.75)
cut=lambda r,t,w3:fm.budget_cut30(r['s'],t,r['day'],w3=w3)
def one(bt):
  def f(r):
    n=[t for t in r['r54'] if t[0]==bt]; return n
  return f
arms={'B6(R54)':lambda r:cut(r,r['r54'],1.0),'B7(R54)':lambda r:cut(r,r['r54'],.5),'B6(PRIO_A)':lambda r:cut(r,R.reprioritise(r,r['A'],la),1.0),'B7(PRIO_A)':lambda r:cut(r,R.reprioritise(r,r['A'],la),.5)}
if __name__=='__main__':
  for nm,S in(('FIT',fit),('TEST',te)):
    S=[r for r in S if len(set(len(f(r)) for f in arms.values()))==1]
    print(nm,len(S))
    for a,x in C.compare(S,arms,lambda r:len(arms['B6(R54)'](r))).items(): print('  ',a,{k:(round(v,1) if isinstance(v,float) else tuple(round(y) for y in v) if isinstance(v,tuple) else v) for k,v in x.items()})
    for bt in('EXACTA','TRIFECTA','TRIO'):
      x=R.pfs(S,one(bt));x.pop('rows');print('   R54 part',bt,{k:round(v,1) for k,v in x.items() if v is not None})
  m=[r for r in te if r['MKT']]
  for a,f in(('A',lambda r:r['A']),('MKT',lambda r:r['MKT']),('KRS',lambda r:R.pool(r,(0,1)))): print('CAL',a,len(m),C.calibration(m,f))
