"""Pure set-theoretic temporal-annotation counterexample; no music data or rendering."""
from itertools import combinations,product
from collections import defaultdict,Counter
import json
def compute():
 subsets=list(map(frozenset,combinations(range(6),2)));buckets=defaultdict(Counter)
 for a,b,c in product(subsets,repeat=3):
  key=(len(a&b),len(a&c),len(b&c));buckets[key][len(a&b&c)]+=1
 target=buckets[(1,1,1)]
 return {'abstract_triples':len(subsets)**3,'pairwise_summary_classes':len(buckets),'mixed_triple_classes':sum(len(x)>1 for x in buckets.values()),'target_pairwise_overlap_111':dict(sorted(target.items())),'max_triple_overlap_spread':max(max(x)-min(x) for x in buckets.values())}
if __name__=='__main__':print(json.dumps(compute(),indent=2,sort_keys=True))
