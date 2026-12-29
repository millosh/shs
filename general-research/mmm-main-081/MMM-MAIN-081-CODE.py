"""Counterfactual score tables with three observed baselines and two unknown alternatives per context."""
from itertools import product
from collections import Counter
import json
def solve():
 h=Counter()
 for v in product(range(3),repeat=6):
  r=[max(0,v[2*i]-i,v[2*i+1]-i) for i in range(3)]
  h[sum(x>0 for x in r),sum(r)]+=1
 return {'tables':sum(h.values()), 'joint_histogram':[{'strictly_better_contexts':k,'total_regret':r,'count':n} for (k,r),n in sorted(h.items())], 'min_regret':min(r for k,r in h),'max_regret':max(r for k,r in h),'locally_maximal_everywhere':h[0,0]}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))
