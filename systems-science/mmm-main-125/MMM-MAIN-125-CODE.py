from itertools import permutations
from collections import defaultdict
from fractions import Fraction as F
import json
a=(0,1,2,3);h=defaultdict(list)
for b in permutations(a):
 mix=[F(x+y,2) for x,y in zip(a,b)]
 mu=sum(mix)/4;var=sum((v-mu)**2 for v in mix)/4
 advantage=sum(max(x,y) for x,y in zip(a,b))/F(4)-mu
 h[str(advantage)].append(var)
print(json.dumps({'permutations':24,'advantage_classes':{k:{'n':len(v),'variance_min':str(min(v)),'variance_max':str(max(v)),'variances':[str(a) for a in sorted(set(v))]} for k,v in sorted(h.items(),key=lambda z:F(z[0]))},'ambiguous_classes':sum(len(set(v))>1 for v in h.values())},indent=2))
