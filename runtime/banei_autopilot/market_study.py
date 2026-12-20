"""市場人気を超える識別力があるかの検証（ChatGPT 司令部 12/20 P1-1、結果既知の事後研究・記録のみ）。
発走前に凍結した評価（R*.json / R*.rev2.json）の単勝オッズと win_score・place_score で、条件付きロジット
（勝ち馬）と Plackett-Luce（1〜3着の順）を最尤推定する。時間順に前半で推定して後半で負の対数尤度を比べる。
本番の予想・券面・昇格判定には使わない。
"""
import json,glob,math,pathlib
import numpy as np
import sys
root=pathlib.Path(sys.argv[1] if len(sys.argv)>1 else 'output_ban')
R=[]
for rvf in sorted(root.glob('20*/review/R*.review.json')):
    rv=json.loads(rvf.read_text())
    if not rv.get('order') or rv.get('refund'): continue
    d=rvf.parent.parent; k=rvf.name[1:3]
    f=d/(f'R{k}.rev2.json' if rv.get('revision')==2 else f'R{k}.json')
    if not f.exists(): f=d/f'R{k}.json'
    rows=[r for r in json.loads(f.read_text())['evaluation']['rows'] if r.get('odds') and r.get('win_score') is not None and r.get('place_score') is not None]
    if len(rows)<5: continue
    o=rv['order'][:3]
    if not set(o)<= {r['no'] for r in rows}: continue
    lo=np.array([math.log(1/r['odds']) for r in rows]); ws=np.array([r['win_score'] for r in rows]); ps=np.array([r['place_score'] for r in rows])
    z=lambda x:(x-x.mean())/(x.std() or 1)
    idx={r['no']:i for i,r in enumerate(rows)}
    R.append((d.name,k,lo,z(ws),z(ps),[idx[n] for n in o]))
print('races',len(R),R[0][0],R[-1][0])
def nll(beta,data,X,top):
    s=0
    for r in data:
        x=np.stack([r[j] for j in X],1)@beta
        avail=list(range(len(x)))
        for pos in r[5][:top]:
            m=x[avail].max(); s-= x[pos]-m-math.log(np.exp(x[avail]-m).sum()); avail.remove(pos)
    return s
def fit(data,X,top):
    b=np.zeros(len(X))
    for it in range(60):
        g=np.zeros(len(b));H=np.zeros((len(b),len(b)))
        for r in data:
            F=np.stack([r[j] for j in X],1);x=F@b;avail=list(range(len(x)))
            for pos in r[5][:top]:
                e=np.exp(x[avail]-x[avail].max());p=e/e.sum();Fa=F[avail]
                mu=p@Fa; g+=F[pos]-mu; H-= (Fa*p[:,None]).T@Fa - np.outer(mu,mu); avail.remove(pos)
        step=np.linalg.solve(H,g); b-=step
        if abs(step).max()<1e-8: break
    return b, np.sqrt(np.diag(np.linalg.inv(-H)))
n=len(R); tr,te=R[:n//2],R[n//2:]
for top,name in ((1,'勝ち馬'),(3,'1〜3着の順（PL）')):
    print('==',name)
    for X,lab in (([2],'市場のみ'),([2,3],'市場+win_score'),([2,4],'市場+place_score'),([3],'win_scoreのみ')):
        b,se=fit(R,X,top); 
        bt,_=fit(tr,X,top); 
        print(f' {lab:16s} 係数={np.round(b,3)} SE={np.round(se,3)} 全体NLL={nll(b,R,X,top):.1f} 後半NLL(前半で推定)={nll(bt,te,X,top):.1f}')
