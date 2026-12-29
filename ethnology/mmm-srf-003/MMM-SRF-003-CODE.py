"""Abstract path/cycle participation topology, not a dance reconstruction."""
from itertools import combinations
from math import comb
from fractions import Fraction as F
import json
def solve():
 out=[]
 for n in range(4,13):
  for k in (1,2):
   for cycle in (False,True):
    counts=[];pairs=[]
    for missing in combinations(range(n),k):
     remaining=set(range(n))-set(missing);sizes=[]
     while remaining:
      q=[remaining.pop()];size=0
      while q:
       i=q.pop();size+=1
       for j in ((i-1)%n,(i+1)%n) if cycle else (i-1,i+1):
        if j in remaining:remaining.remove(j);q.append(j)
      sizes.append(size)
     counts.append(len(sizes));pairs.append(sum(comb(s,2) for s in sizes))
    out.append(dict(n=n,missing=k,topology='cycle' if cycle else 'path',cases=len(counts),connected_cases=counts.count(1),mean_reachable_pair_fraction=str(F(sum(pairs),len(pairs)*comb(n-k,2)))))
 return out
if __name__=='__main__':print(json.dumps(solve(),indent=2))
