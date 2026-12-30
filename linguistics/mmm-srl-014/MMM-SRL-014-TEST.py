import json
from fractions import Fraction as F
r=json.load(open('MMM-SRL-014-RESULTS.json'))
for key in ['exact','base']:
 a,b=r['inventory']
 if key=='base':a=[x.partition(':')[0] for x in a];b=[x.partition(':')[0] for x in b]
 labels=sorted(set(a+b));rows=[(x,int(x in a),int(x in b)) for x in labels];v=r[key]
 assert sum(x[1] for x in rows)==v['set_count'] and sum(x[2] for x in rows)==v['parcolab_count']
 assert sum(p*q for _,p,q in rows)==v['common'] and len(rows)==v['union']
 assert F(v['jaccard'])==F(sum(p*q for _,p,q in rows),len(rows))
 assert [x for x,p,q in rows if p and not q]==v['set_only'] and [x for x,p,q in rows if q and not p]==v['parcolab_only']
print('PASS: independent incidence-row calculation for label inventory summaries')
