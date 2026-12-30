from fractions import Fraction as F
from itertools import permutations
from collections import Counter
import json
# Four equal-mass abstract feeds, nonselective splitting, no process parameters.
g=(1,2,3,4); y=(1,2,3,4)
hist=Counter()
for p in permutations(y):
    C=sum(p); T=20-C
    c=sum(a*b for a,b in zip(g,p))
    t=sum(a*(5-b) for a,b in zip(g,p))
    assert c+t==50
    hist[str(F(c,50))]+=1
print(json.dumps({'assignments':24,'mass_yield':str(F(C,20)),'feed_grade':str(F(sum(g),20)),'component_recovery_bounds':[str(min(map(F,hist))),str(max(map(F,hist)))],'recovery_counts':dict(sorted(hist.items(),key=lambda kv:F(kv[0])))},indent=2))
