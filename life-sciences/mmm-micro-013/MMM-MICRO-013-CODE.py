"""Anonymous two-site counts, equal count depth, without replacement."""
import json
from itertools import product
from collections import defaultdict
from fractions import Fraction as F
from math import comb
def profiles(n=4):
    return [(a,b,n-a-b) for a in range(n+1) for b in range(n-a+1)]
def expected_richness(x,m=2):
    n=sum(x)
    return sum(1-F(comb(n-c,m),comb(n,m)) for c in x)
def run():
    groups=defaultdict(list)
    p=profiles()
    for a,b in product(p,repeat=2):
        pool=tuple(x+y for x,y in zip(a,b))
        q=(expected_richness(a)+expected_richness(b))/2
        groups[pool].append((a,b,q))
    amb={k:v for k,v in groups.items() if len({q for a,b,q in v})>1}
    k=max(amb,key=lambda k:max(q for _,_,q in amb[k])-min(q for _,_,q in amb[k]))
    v=amb[k]; low=min(v,key=lambda x:x[-1]); high=max(v,key=lambda x:x[-1])
    return dict(fixtures=len(p)**2,pool_cells=len(groups),ambiguous_cells=len(amb),ambiguous_fixtures=sum(map(len,amb.values())),max_gap=str(high[-1]-low[-1]),witness_pool=k,low=[*low[:2],str(low[-1])],high=[*high[:2],str(high[-1])],pooled_expectation=str(expected_richness(k)))
if __name__=='__main__':print(json.dumps(run(),indent=2))
