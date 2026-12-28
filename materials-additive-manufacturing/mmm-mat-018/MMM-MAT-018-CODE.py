"""Ideal digital edge length, not a slicer or machine trajectory."""
from fractions import Fraction as F
from itertools import product
import json
def case(a,b,n):
 # endpoints integer mm, grid pitch 1/n mm. Both exactly represented.
 x,y=a*n,b*n;cardinal=(x+y)*F(1,n)
 l2sq=a*a+b*b
 return cardinal,F(cardinal*cardinal,l2sq)
def run():
 rows=[(a,b,n,*case(a,b,n)) for a,b in product(range(7),repeat=2) if a or b for n in (1,2,4,8)]
 return {'fixtures':len(rows),'directions':48,'pitches_mm':['1','1/2','1/4','1/8'],'exact_length_fixtures':sum(r[4]==1 for r in rows),'over_10pct_fixtures':sum(r[4]>F(121,100) for r in rows),'max_squared_ratio':str(max(r[4] for r in rows)),'refinement_same_ratio':all(len({case(a,b,n)[1] for n in (1,2,4,8)})==1 for a,b in product(range(7),repeat=2) if a or b),'345_example':{'target_mm':5,'edge_sum_mm':7,'ratio':str(F(7,5))}}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
