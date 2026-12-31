import sys,json,pickle,numpy as np
sys.path[:0]=['/home/claude/keibametrics-runtime']
src=open('/home/claude/work/hpfs.py').read().split("for nm,S in")[0]
exec(src)
root='/home/claude/work/au/output'
new=[r for r in R.load(root) if '2026-12-29'<=r['day']<='2026-12-31' and r['MKT']]
fz={d:json.load(open(f'/home/claude/keibametrics-runtime/research/hq22_20261226/h/freeze/{d}.json'))['races'] for d in('2026-12-29','2026-12-30','2026-12-31')}
S=[]
for r in new:
    p={int(h):v for h,v in fz[r['day']][r['key']]['p'].items() if int(h) in r['A']}
    if set(p)==set(r['A']): z=sum(p.values());r['H']={h:v/z for h,v in p.items()};S.append(r)
print('12/29-31',len(S))
m=lambda r,w:dict(zip(*mix(r,w)))
for k,w in(('A',{'A':1}),('H',{'H':1}),('MKT',{'MKT':1}),('H+MKT',HM)): print('  LL',k,round(R.ll(S,lambda r:m(r,w)),4),'top3',sum(r['o3'][0] in R.top(m(r,w),3) for r in S),'top1',sum(r['o3'][0]==R.top(m(r,w),1)[0] for r in S))
d=[float(np.log(m(r,HM)[r['o3'][0]]/m(r,{'MKT':1})[r['o3'][0]])) for r in S];print('  H+MKT over MKT',round(np.mean(d),4),R.day_ci(S,d),[round(np.mean([x for x,r in zip(d,S) if r['day']==q]),3) for q in fz])
old=te
for nm,T in(('12/17-28(replay)',old),('12/29-31(after fix)',S),('12/4-31 all',fit+old+S)):
    print(nm,len(T));b=R.pfs(T,arms['R54 正式base'])['rows']
    for a,f in arms.items():
        if a in('A 確率順','正式候補をH+MKT順'): continue
        x=R.pfs(T,f);rw=x.pop('rows');q=[u[1]-u[0]-v[1]+v[0] for u,v in zip(rw,b)]
        print('  %-16s PFS %.1f ex3 %.1f hit %d black %d  %+.0f/R (%.0f..%.0f)'%(a,x['pfs'],x['pfs_wo3'],x['hit'],x['black'],np.mean(q),*R.day_ci(T,q)))
