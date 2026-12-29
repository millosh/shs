"""Synthetic three-layer documentation relation; no actual household participants."""
from itertools import combinations,product
from collections import Counter,defaultdict
import json
def run():
 left=list(combinations(list(product(range(2),range(3))),3));right=list(combinations(list(product(range(3),range(2))),3))
 hist=Counter();w={};by=defaultdict(Counter)
 for L,R in product(left,right):
    paths=[(a,b,c) for a,b in L for bb,c in R if b==bb]
    n=len(set((a,c) for a,b,c in paths));k=len(set(b for a,b,c in paths))
    hist[n]+=1;by[k][n]+=1;w.setdefault(n,(L,R))
 return {'fixtures':len(left)*len(right),'reachable_endpoint_pair_histogram':dict(sorted(hist.items())),'by_active_intermediary_count':{str(k):dict(v) for k,v in sorted(by.items())},'witnesses':w}
if __name__=='__main__':print(json.dumps(run(),indent=2))
