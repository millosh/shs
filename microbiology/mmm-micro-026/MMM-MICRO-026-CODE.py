from itertools import combinations,product
from fractions import Fraction as F
from collections import Counter
import json
def run():
 h=Counter();fixed={}
 for a,b in product(range(5),repeat=2):
  x=[1]*a+[0]*(4-a);y=[1]*b+[0]*(4-b)
  strat=F(sum(i!=j for i,j in product(x,y)),16)
  pooled=F(sum(i!=j for i,j in combinations(x+y,2)),28)
  h['greater' if strat>pooled else 'less' if strat<pooled else 'equal']+=1
  if a+b==4:fixed[f'{a},{b}']={'balanced':str(strat),'pooled':str(pooled)}
 return {'configurations':25,'balanced_vs_pooled':dict(h),'equal_total_A4_B4':fixed}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
