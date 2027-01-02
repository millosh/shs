import json,subprocess,sys
from itertools import product
from collections import Counter
r=json.loads(subprocess.check_output([sys.executable,'MMM-SRF-033-CODE.py']))
# Independent free-corner reconstruction, algebraic remaining entries, all predictor maps.
h=Counter()
for a,b,c,d in product(range(5),repeat=4):
    j=4-a-b;k=4-c-d;l=4-a-c;m=4-b-d;n=4-l-m
    t=((a,b,j),(c,d,k),(l,m,n))
    if min(v for row in t for v in row)<0:continue
    scores=[(sum(t[i][p[i]] for i in range(3)),len(set(p))) for p in product(range(3),repeat=3)]
    u=max(q for q,k in scores);v=max(q for q,k in scores if k==3);h[u,v]+=1
assert sum(h.values())==r['tables']
for q in r['histogram']:
    u,b=q['row_modal_correct'],q['one_to_one_correct'];t=q['witness']
    assert h[u,b]==q['count'] and [sum(x) for x in t]==[4]*3 and [sum(x[i] for x in t) for i in range(3)]==[4]*3
    assert sum(max(x) for x in t)==u and max(sum(t[i][p[i]] for i in range(3)) for p in product(range(3),repeat=3) if len(set(p))==3)==b
assert len(r['histogram'])==len(h) and r['max_loss_one_to_one']==max(u-b for u,b in h)
print('PASS: independent four-free-cell table reconstruction and all 27 predictor maps.')
