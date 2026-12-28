"""Anonymous closed occupancy/detection model; no organisms or sampling protocol."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
import json
G=[F(i,8) for i in range(1,9)]
def joint(psi,p,r):
 return (1-2*psi*p+psi*r,psi*(p-r),psi*(p-r),psi*r)
def run():
 a,b=defaultdict(set),defaultdict(set)
 for psi,p in product(G,repeat=2):
  a[psi*p].add((psi,p));b[joint(psi,p,p*p)].add((psi,p))
 # conditional exchangeable two-read law, dependency arbitrary on eighth grid
 c=defaultdict(set)
 for psi,p,r in product(G,G,[F(i,8) for i in range(9)]):
  if max(0,2*p-1)<=r<=p:c[joint(psi,p,r)].add((psi,p,r))
 target=joint(F(1,2),F(1,2),F(1,4))
 return {'independent_models':64,'single_summary_classes':len(a),'single_ambiguous_classes':sum(len(x)>1 for x in a.values()),'single_max_models':max(map(len,a.values())),'joint_independent_classes':len(b),'joint_independent_ambiguous':sum(len(x)>1 for x in b.values()),'dependent_models':sum(map(len,c.values())),'dependent_joint_classes':len(c),'dependent_ambiguous_classes':sum(len(x)>1 for x in c.values()),'dependent_example_joint':[str(x) for x in target],'dependent_example_models':[[str(z) for z in row] for row in sorted(c[target])]}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
