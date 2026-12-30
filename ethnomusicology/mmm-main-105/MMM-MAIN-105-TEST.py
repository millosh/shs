"""Independent occupancy contingency count via multinomial coefficients."""
from itertools import product
from collections import defaultdict,Counter
from math import factorial
import json
d=json.load(open('MMM-MAIN-105-RESULTS.json'));b=defaultdict(Counter)
# 8 membership categories, count assignments subject to column marginals.
for x in product(range(3),repeat=7):
 z=6-sum(x)
 if not 0<=z<=6:continue
 counts=(z,)+x
 if any(sum(counts[i] for i in range(8) if i&mask)!=2 for mask in (1,2,4)):continue
 k=tuple(sum(counts[i] for i in range(8) if i&m==m) for m in (3,5,6));mult=factorial(6)
 den=1
 for c in counts:den*=factorial(c)
 b[k][counts[7]]+=mult//den
assert sum(sum(v.values()) for v in b.values())==d['abstract_triples']
assert len(b)==d['pairwise_summary_classes'] and sum(len(v)>1 for v in b.values())==d['mixed_triple_classes']
assert {str(k):v for k,v in b[1,1,1].items()}==d['target_pairwise_overlap_111']
print('PASS alternate contingency-table multinomial enumeration; no musical content.')
