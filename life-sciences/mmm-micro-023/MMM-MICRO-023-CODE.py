"""Rounded rarefaction curves in a finite anonymous count fixture."""
import json
from itertools import combinations
from math import comb
from fractions import Fraction as F
from collections import defaultdict

def parts(n,lo=1):
 if n==0:yield ()
 for a in range(lo,n+1):
  for b in parts(n-a,a):yield (a,)+b
def curve(p):
 n=sum(p)
 return tuple(sum(1-F(comb(n-a,m),comb(n,m)) for a in p) for m in range(1,n+1))
def solve():
 ps=list(parts(12)); out={'partitions':len(ps),'N':12}
 for q in (1,10,100):
  g=defaultdict(list)
  for p in ps:g[tuple(round(q*v) for v in curve(p))].append(p)
  out[str(q)]={'classes':len(g),'ambiguous_classes':sum(len(v)>1 for v in g.values()),'max_preimage':max(map(len,g.values())),'witness':next((v for v in g.values() if len(v)>1),[])}
 return out
if __name__=='__main__':print(json.dumps(solve(),indent=2))
