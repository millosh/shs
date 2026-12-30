from itertools import permutations
from collections import Counter
import json
x=range(1,6);dist=Counter();witness={}
for e in permutations(range(-2,3)):
 c=sum((i-3)*j for i,j in zip(x,e))
 dist[c]+=1;witness.setdefault(c,list(e))
print(json.dumps({'fixtures':sum(dist.values()),'bias':0,'sum_squared_error':10,'slope_denominator':10,'slope_numerator_distribution':dict(sorted(dist.items())),'extreme_witnesses':[witness[min(dist)],witness[max(dist)]]},sort_keys=True,indent=2))
