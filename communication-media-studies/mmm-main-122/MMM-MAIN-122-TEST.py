from itertools import combinations
from collections import Counter
import math,subprocess,json,sys
# Independent enumerate allocations of 12 distinct tokens (4 per category), deduplicate tables.
v=set()
for s in combinations(range(12),6):
 a=tuple(sum(i//4==j for i in s) for j in range(3));v.add((a,tuple(4-k for k in a)))
d=Counter(math.prod(k**k for row in x for k in row if k) for x in v)
r=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-122-CODE.py']))
assert r['tables']==len(v)==19 and r['exact_product_histogram']=={str(k):n for k,n in d.items()}
assert abs(r['conditional_entropy_bits'][0]-(math.log2(6)-(4*math.log2(4)*2+2*math.log2(2)*2)/12))<1e-11
assert abs(r['conditional_entropy_bits'][1]-math.log2(3))<1e-11
print('PASS: labelled-item subset enumeration; exact product histogram and entropy extrema.')
