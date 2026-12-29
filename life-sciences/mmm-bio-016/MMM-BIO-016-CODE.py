"""Anonymous equal-abundance components, exact old-label survival."""
import json
from itertools import combinations_with_replacement
from fractions import Fraction as F
from collections import defaultdict
def run():
 d=defaultdict(list)
 for p in combinations_with_replacement(range(1,8),4):
  s1=F(sum(p),32);s2=F(sum(x*x for x in p),256)
  d[s1].append((p,s2))
 amb={k:v for k,v in d.items() if len({q for _,q in v})>1}
 k,v=max(amb.items(),key=lambda z:max(q for _,q in z[1])-min(q for _,q in z[1]))
 lo=min(v,key=lambda z:z[1]);hi=max(v,key=lambda z:z[1])
 return dict(profiles=sum(map(len,d.values())),first_moment_cells=len(d),second_step_ambiguous_cells=len(amb),ambiguous_profiles=sum(map(len,amb.values())),max_second_step_gap=str(hi[1]-lo[1]),witness_first_step=str(k),low=[lo[0],str(lo[1])],high=[hi[0],str(hi[1])])
if __name__=='__main__':print(json.dumps(run(),indent=2))
