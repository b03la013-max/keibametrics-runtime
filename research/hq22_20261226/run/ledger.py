import sys,json,csv,hashlib,subprocess; sys.path.insert(0,'/home/claude/keibametrics-runtime'); sys.path.insert(0,'/home/claude/work')
from datetime import datetime,timezone,timedelta
from research.hq22_20261226 import lineage as L, roles as R
from run_cmp import cut
root='/home/claude/work/au/output';day='2026-12-25'
lin={x['race']:x for x in L.day(f'{root}/{day}')};ro={r['key']:r for r in R.load(root) if r['day']==day}
o='/home/claude/keibametrics-runtime/research/hq22_20261226/ledger_20261225_47R.csv';from collections import Counter;C=Counter();CP=Counter()
with open(o,'w',newline='') as f:
  w=csv.writer(f);w.writerow('race,first_failure,winner_in_W,winner_in_W_same_width_modelA,second_in_P2,second_in_P2_same_width_modelA,MEC_net,R54_60_net,VENUE_60_net,FINAL_net,lost_winning_tickets(reason),R54_priorityA_60_net,B7_30_net,summary_sha256'.split(','))
  for k,x in sorted(lin.items()):
    rv=json.loads(subprocess.run(['git','show',f'origin/local-autopilot-data:output/{day}/review/{k}.review.json'],capture_output=True,text=True).stdout)
    r=ro.get(k);n=lambda s:x['settled'][s][1]-x['settled'][s][0]
    if r:
      r['s']=json.load(open(f'{root}/{day}/formal/{k}.summary.json'));h=r['o3'];p2=[z for z in r['p2'] if z!=h[0]]
      a=[h[0] in r['w'],h[0] in R.top(r['A'],len(r['w'])),h[1] in p2,h[1] in R.top(R.cond(r['A'],h[:1],.9),len(p2))]
      q=R.pay(r,R.reprioritise(r,r['A'],(.9,.75)));b=R.pay(r,cut(r,r['r54'],.5));e=[q[1]-q[0],b[1]-b[0]]
      C.update(W=a[0],WA=a[1],P2=a[2],P2A=a[3])
    else: a=['UNKNOWN']*4;e=['UNKNOWN']*2
    CP[rv['first_material_failure']]+=1
    w.writerow([k,rv['first_material_failure'],*a,*map(n,L.STAGES),' / '.join(f"{t['ticket']} {t['payout']} {t['reason']}" for t in x['winning_tickets'] if t['last']!='FINAL'),*e,hashlib.sha256(open(f'{root}/{day}/formal/{k}.summary.json','rb').read()).hexdigest()])
print(len(lin),len(ro),C,CP)
pre={'id':'HQ22-F01','directive':'KM-LOCAL-HQ22-20261226-P0P1P2-R1','classification':'PRIVATE RESEARCH / RECORD ONLY','registered_at':datetime.now(timezone(timedelta(hours=9))).isoformat(timespec='seconds'),
'hypothesis':'At the same width as the formal roles, the pre-race frozen stat model A covers more winners (W) and more seconds given the winner (P2|W).',
'forward_from':'2026-12-27','arms':{'base':'formal roles W / P2 of the delivered Revision 1','cand':'top-|W| by win_prob.A ; top-|P2 minus winner| by A^lambda without the winner'},
'model':'stat_model A as frozen per race in formal/<key>.statmodel.json (weekly walk-forward refit is part of the arm; the file records model_sha256)',
'harville_lambda':{'P2':0.9,'fitted_on':'2026-12-04..2026-12-16'},'population':'every formal race with a statmodel record written before post; races missing a source are listed, not dropped silently',
'decision':{'min_races':100,'min_days':10,'rule':'one look, at the first day both minimums are met; REPRODUCED only if the day-block 90% lower bound of the paired difference is > 0 for BOTH W and P2|W','looks':1},
'not_claimed':'No ticket, budget, role or method change follows from REPRODUCED. C37 / C42 already show that covering more winners can lower PFS.',
'replay_already_seen':'2026-12-17..26, 255 races (not forward)'}
json.dump(pre,open('/home/claude/keibametrics-runtime/research/hq22_20261226/PREREG_HQ22_F01.json','w'),ensure_ascii=False,indent=1)
