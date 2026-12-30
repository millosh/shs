import json
from collections import Counter,defaultdict
r=json.load(open('MMM-MAIN-124-RESULTS.json'));d=defaultdict(Counter)
for m in range(512):
 if m.bit_count()!=4:continue
 rows=[[(m>>(3*i+j))&1 for j in range(3)] for i in range(3)]
 cut=sum(abs(x-y) for row in rows for x,y in zip(row,row[1:]))+sum(abs(x-y) for col in zip(*rows) for x,y in zip(col,col[1:]))
 mismatch=2*sum(row[0]!=row[2] for row in rows)
 d[cut][mismatch]+=1
assert sum(sum(c.values()) for c in d.values())==r['layouts']==126
for k,c in d.items(): assert r['classes'][str(k)]=={'n':sum(c.values()),'mismatch_min':min(c),'mismatch_max':max(c),'hist':{str(v):n for v,n in c.items()}}
assert r['ambiguous_classes']==sum(len(c)>1 for c in d.values())
print('PASS independent bitmask row/column and reflection-pair oracle')
