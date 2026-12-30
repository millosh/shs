"""Anonymous finite binary records; not biological samples."""
from itertools import combinations,product
from collections import Counter
import json
labels='ABCD';t=Counter()
for abc in product([0,1],repeat=3):
 a,b,c=abc;s=(-1)**sum(abc)
 t[(a,b,c,0)]+=s
 t[(a,b,0,c)]-=s
u=[k for k,v in t.items() for _ in range(max(v,0))]
v=[k for k,v in t.items() for _ in range(max(-v,0))]
def stats(rows):
 return {'n':len(rows),'row_richness':[sum(sum(r)==k for r in rows) for k in range(5)],
 'single_counts':[sum(r[i] for r in rows) for i in range(4)],
 'pairs':{''.join(labels[i] for i in pair):sum(all(r[i] for i in pair) for r in rows) for pair in combinations(range(4),2)},
 'triples':{''.join(labels[i] for i in pair):sum(all(r[i] for i in pair) for r in rows) for pair in combinations(range(4),3)}}
print(json.dumps({'positive_rows':u,'negative_rows':v,'first':stats(u),'second':stats(v)},indent=2))
