from itertools import product
from collections import defaultdict
import json
r=json.load(open('MMM-BIO-034-RESULTS.json'));d=defaultdict(set)
for x in product(range(7),repeat=5):
 p=tuple(sorted(x));d[(sum(x),sum(a*a for a in x))].add(p)
assert r['reference_panels']==sum(map(len,d.values())) and r['moment_classes']==len(d)
z={}
for k,ps in d.items():
 v=[next((i for i,a in enumerate(p) if a>3),len(p)) for p in ps]
 if min(v)<max(v):z[','.join(map(str,k))]=[len(v),min(v),max(v)]
assert z==r['ambiguous_examples'] and len(z)==r['ambiguous_classes']
print('PASS ordered Cartesian panel enumeration and rank cutoff')
