import sys,time,pickle,numpy as np,lightgbm as lgb
sys.path.insert(0,'/home/claude/keibametrics-runtime')
from research.hq22_20261226 import hist_model as H
t=time.time();R=H.nar_races('/home/claude/work/nar');print(len(R),sum(len(r['runners']) for r in R),R[0]['day'],R[-1]['day'],round(time.time()-t))
D=H.featurise(R,'2024-01-01');print('feat',len(D),round(time.time()-t))
pickle.dump(D,open('/home/claude/work/hfeat.pkl','wb'))
