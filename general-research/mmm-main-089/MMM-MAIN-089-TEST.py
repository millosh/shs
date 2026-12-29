import json
from collections import Counter
r=json.load(open('MMM-MAIN-089-RESULTS.json'))
# Bitmask oracle; for a subset with k worlds, hull h worlds,
# exact constant predicates lost after expansion = 2*(2^(4-k)-2^(4-h)).
hist=Counter();by_size=Counter();summaries=set()
for m in range(1,16):
 x=m&3!=0, m&12!=0; y=m&5!=0,m&10!=0
 summaries.add((x,y))
 h=(sum(x)*sum(y));k=m.bit_count()
 if h>k:hist[2*((1<<(4-k))-(1<<(4-h)))]+=1;by_size[k]+=1
assert len(summaries)==r['atomic_summaries']
assert hist==Counter({int(k):v for k,v in r['changed_query_count_histogram'].items()})
assert by_size==Counter({int(k):v for k,v in r['nonrectangular_by_set_size'].items()})
assert [z['exact_equivalence'] for z in r['equivalence_witness']]==['1','0','U']
assert all(z['hull_equivalence']=='U' and z['summary']==['U','U'] for z in r['equivalence_witness'])
print('PASS: independent bitmask projection and closed-form lost-constant query census')
