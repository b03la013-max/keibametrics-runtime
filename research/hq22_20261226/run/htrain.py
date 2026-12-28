import sys,time,pickle,json,numpy as np,lightgbm as lgb
sys.path.insert(0,'/home/claude/keibametrics-runtime')
from research.hq22_20261226 import hist_model as H
D=pickle.load(open('/home/claude/work/hfeat.pkl','rb'))
def pack(S):
    X=np.vstack([x for _,x in S]);s=np.array([len(x) for _,x in S]);f=np.concatenate([[x['fin'] or 99 for x in r['runners']] for r,_ in S]).astype(float);return X,s,f
tr=pack([d for d in D if d[0]['day']<'2026-07-01']);va=[d for d in D if '2026-07-01'<=d[0]['day']<'2026-09-01'];te=[d for d in D if d[0]['day']>='2026-09-01']
V=pack(va)
def split(p,S):
    o=0
    for r,x in S: yield r,p[o:o+len(x)]; o+=len(x)
def ev(p,S):
    ll=[];w1=w3=0;t=[]
    for r,s in split(p,S):
        q=H.softmax(s);f=[x['fin'] for x in r['runners']]
        if f.count(1)!=1: continue
        i=f.index(1);ll.append(-np.log(max(q[i],1e-9)));k=np.argsort(-q);w1+=k[0]==i;w3+=i in k[:3]
    n=len(ll);return round(np.mean(ll),4),round(w1/n,4),round(w3/n,4),n
def pop(S):
    w1=w3=n=0
    for r,_ in S:
        f=[x['fin'] for x in r['runners']]
        if f.count(1)!=1:continue
        q=r['runners'][f.index(1)]['pop'] or 99;n+=1;w1+=q==1;w3+=q<=3
    return round(w1/n,4),round(w3/n,4),n
if __name__=='__main__':
    cat=[len(H.FEATURES)+len(H.REL)]
    best=None
    for lv,mn,l2 in ((31,200,10),(63,200,20)):
        t=time.time();ds=lgb.Dataset(tr[0],tr[2],categorical_feature=cat,free_raw_data=False)
        P=dict(objective=H.pl_objective(tr[1],tr[2]),num_leaves=lv,min_data_in_leaf=mn,lambda_l2=l2,min_sum_hessian_in_leaf=5,learning_rate=.05,feature_fraction=.5,bagging_fraction=.8,bagging_freq=1,verbose=-1,num_threads=2,seed=22)
        f0=P['objective'];P['objective']=lambda pr,d:f0(pr)
        P['bagging_freq']=0
        b=lgb.train(P,ds,num_boost_round=2400)
        sc=[(ev(b.predict(V[0],num_iteration=k),va),k) for k in range(300,2401,300)]
        m=min(sc);print(lv,mn,l2,round(time.time()-t),m,sc[-1])
        if best is None or m[0][0]<best[0][0]: best=(m[0],m[1],b,(lv,mn,l2))
    _,k,b,cfg=best;print('chosen',cfg,k,'valid',best[0],'pop',pop(va))
    p=b.predict(pack(te)[0],num_iteration=k);print('TEST 9-11',ev(p,te),'market rank top1/top3',pop(te))
    n=H.FEATURES+['rel_'+x for x in H.REL]+H.CONTEXT;im=b.feature_importance('gain');print([(n[i],round(im[i]/im.sum(),3)) for i in np.argsort(-im)[:18]])
    b.save_model('/home/claude/work/h.txt',num_iteration=k);json.dump({'cfg':cfg,'k':k},open('/home/claude/work/h.json','w'))
