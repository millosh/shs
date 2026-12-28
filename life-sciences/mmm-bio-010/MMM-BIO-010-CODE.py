"""Exact artificial relative RNA-contribution mixture; no real data."""
import itertools,json
from fractions import Fraction as F
P=(F(1,4),F(1,2),F(3,4))
def bulk(a,b,p):return p*a+(1-p)*b
def decompose(a,b,c,d,p,q):
 delta=bulk(c,d,q)-bulk(a,b,p)
 within=bulk(c-a,d-b,p)
 mixture=(q-p)*(c-d)
 return delta,within,mixture
def run():
 counts={k:0 for k in ('fixtures','both_increase','both_decrease','both_increase_bulk_decrease','both_decrease_bulk_increase','both_increase_bulk_equal','both_decrease_bulk_equal','fixed_weights_reversals','observed_increase','observed_decrease','observed_equal')}
 for a,b,c,d in itertools.product(range(1,6),repeat=4):
  for p,q in itertools.product(P,repeat=2):
   delta,within,mix=decompose(a,b,c,d,p,q);counts['fixtures']+=1
   counts['observed_'+('increase' if delta>0 else 'decrease' if delta<0 else 'equal')]+=1
   if a<c and b<d:
    counts['both_increase']+=1
    if delta<=0:counts['both_increase_bulk_'+('decrease' if delta<0 else 'equal')]+=1
   if a>c and b>d:
    counts['both_decrease']+=1
    if delta>=0:counts['both_decrease_bulk_'+('increase' if delta>0 else 'equal')]+=1
   if p==q and ((a<c and b<d and delta<0) or (a>c and b>d and delta>0)):counts['fixed_weights_reversals']+=1
 return counts
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
