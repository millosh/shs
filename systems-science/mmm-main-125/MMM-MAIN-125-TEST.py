import json,itertools
from collections import defaultdict
from fractions import Fraction as F
r=json.load(open('MMM-MAIN-125-RESULTS.json'));d=defaultdict(list)
for b in itertools.product(range(4),repeat=4):
 if len(set(b))!=4:continue
 adv=F(sum(abs(i-b[i]) for i in range(4)),8)
 var=F(5,8)+sum((F(i)-F(3,2))*(F(b[i])-F(3,2)) for i in range(4))/8
 d[str(adv)].append(var)
assert sum(map(len,d.values()))==r['permutations']
for k,v in d.items():assert r['advantage_classes'][k]=={'n':len(v),'variance_min':str(min(v)),'variance_max':str(max(v)),'variances':[str(a) for a in sorted(set(v))]}
assert r['ambiguous_classes']==sum(len(set(v))>1 for v in d.values())
print('PASS independent Cartesian, absolute-gap and covariance identity oracle')
