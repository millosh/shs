"""Synthetic repeated-measure reliability summary; no empirical assay."""
import itertools,json
from fractions import Fraction as F
def solve():
 a=tuple(range(4)); ps=list(itertools.permutations(a));d={};n=0
 for b,c in itertools.product(ps,repeat=2):
  n+=1
  r=[sum((2*x-3)*(2*y-3) for x,y in zip(u,v)) for u,v in ((a,b),(a,c),(b,c))]
  k=str(sum(r));d.setdefault(k,{}).setdefault(min(r),(b,c))
 return {'fixtures':n,'correlation_denominator':20,'classes':{k:{'mean_pair_correlation':str(F(int(k),60)),'min_pair_numerators':sorted(x),'min_witness':x[min(x)],'max_witness':x[max(x)]} for k,x in sorted(d.items(),key=lambda x:int(x[0]))},'ambiguous_classes':sum(len(x)>1 for x in d.values())}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))
