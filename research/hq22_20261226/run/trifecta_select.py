"""Same number of trifectas out of the race's own MEC trifectas: does an ordering select? (replay, known results)"""
import sys,json,pickle,glob
sys.path[:0]=['/home/claude/keibametrics-runtime']
import numpy as np
from pathlib import Path
from research.hq22_20261226 import roles as R, value_eval as V
root='/home/claude/work/au/output'
H={(r['day'],r['key']):r['H'] for r in pickle.load(open('/home/claude/work/rows.pkl','rb'))}
for p in glob.glob('/home/claude/keibametrics-runtime/research/hq22_20261226/h/freeze/*.json')+glob.glob(root+'/20*/research/HQ22_F02.json'):
    o=json.load(open(p))
    for k,v in o['races'].items():
        if 'p' in v: H[(o['day'],k)]={int(h):x for h,x in v['p'].items()}
S=[]
for r in R.load(root):
    h=H.get((r['day'],r['key']));
    if not h or not r['MKT']: continue
    h={k:v for k,v in h.items() if k in r['A']}
    if set(h)!=set(r['A']): continue
    z=sum(h.values());r['H']={k:v/z for k,v in h.items()};S.append(r)
T='TRIFECTA'
def pool(r):
    o=[]
    for t in r['r54']+r['mec']:
        if t[0]==T and t not in o and all(x in r['A'] for x in t[1]): o.append(t)
    return o
def pick(w,ratio=None):
    def f(r):
        n=sum(t[0]==T and all(x in r['A'] for x in t[1]) for t in r['r54']);hs,p=V.mix(r,w);p=dict(zip(hs,p));m=dict(zip(*V.mix(r,{'MKT':1})))
        sc={tuple(t[1]):R.score(p,V.LAM,t) for t in pool(r)}
        good=lambda t:0 if ratio is None or sc[tuple(t[1])]/max(R.score(m,V.LAM,t),1e-12)>=ratio else 1
        return sorted(pool(r),key=lambda t:(good(t),-sc[tuple(t[1])],t[1]))[:n]
    return f
def formal(r): return [t for t in r['r54'] if t[0]==T and all(x in r['A'] for x in t[1])]
arms={'正式の並び':formal,'MKT順':pick({'MKT':1}),'A順':pick({'A':1}),'H順':pick({'H':1}),'H+MKT順':pick(V.W),'H+MKT 1.5倍優先':pick(V.W,1.5)}
def ci(S,x,y,n=3000):
    days=sorted({r['day'] for r in S});A=np.array([[sum(z[i][j] for i,r in enumerate(S) if r['day']==d) for z in(x,y) for j in(0,1)] for d in days],float);g=np.random.default_rng(3)
    o=[(lambda s:100*(s[1]/s[0]-s[3]/s[2]))(A[g.integers(0,len(A),len(A))].sum(0)) for _ in range(n)];return tuple(np.percentile(o,[5,95]).round(1))
def line(x):
    i=sum(a for a,_ in x);p=sorted(b for _,b in x);return i,*[round(100*(sum(p)-c)/i,1) for c in(0,p[-1],sum(p[-3:]))],sum(b>0 for b in p)
for nm,a,z in(('12/4-16','2026-12-04','2026-12-16'),('12/17-1/2','2026-12-17','2027-01-02'),('12/29-1/2 (H・重みの固定後)','2026-12-29','2027-01-02')):
    Q=[r for r in S if a<=r['day']<=z];print(nm,len(Q))
    b=[R.pay(r,pool(r)) for r in Q];print('   MEC全部',line(b));base=[R.pay(r,formal(r)) for r in Q]
    for k,f in arms.items():
        x=[R.pay(r,f(r)) for r in Q];print('  ',k,line(x),'' if f is formal else ci(Q,x,base))
