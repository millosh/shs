from itertools import combinations_with_replacement
from collections import defaultdict
from statistics import median
def solve():
 groups=defaultdict(set);n=0
 for x in combinations_with_replacement(range(7),5):
  n+=1;m=median(x);mad=median(abs(y-m) for y in x)
  groups[sum(x),sum(y*y for y in x)].add((m,mad))
 amb={k:v for k,v in groups.items() if len({mad for m,mad in v})>1}
 k=min(amb)
 return {"multisets":n,"moment_classes":len(groups),"MAD_ambiguous_classes":len(amb),"first_ambiguous_sum_sumsq":list(k),"median_MAD_pairs":sorted(map(list,amb[k])),"witnesses":[list(x) for x in combinations_with_replacement(range(7),5) if (sum(x),sum(y*y for y in x))==k]}

if __name__=="__main__":
 import json
 print(json.dumps(solve(),sort_keys=True,indent=2))
