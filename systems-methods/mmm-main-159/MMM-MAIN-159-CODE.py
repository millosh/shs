"""Fresh abstract five-context three-capability matrix. No actual costs or host data."""
from itertools import combinations,product
from collections import Counter
import json
S=[set(x) for x in combinations(range(5),3)]
hist=Counter()
examples={}
for a,b,c in product(S,repeat=3):
 n=[sum(i in p for p in (a,b,c)) for i in range(5)]
 k=(sum(x>=2 for x in n),sum(x==3 for x in n))
 hist[k]+=1
 examples.setdefault(k,[sorted(a),sorted(b),sorted(c)])
print(json.dumps({'matrix_count':sum(hist.values()),'histogram':[{'two_or_more':a,'all_three':b,'count':hist[a,b],'witness':examples[a,b]} for a,b in sorted(hist)],'total_single_capability_successes':9},indent=2))
