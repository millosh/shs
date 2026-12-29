"""Abstract paired compatibility network with incumbent identity matching."""
from itertools import product,permutations
from collections import Counter
import json
def run():
 pairs=[(i,j) for i in range(3) for j in range(3) if i!=j]; hist=Counter();w=None
 for bits in product((0,1),repeat=6):
  E={(i,i) for i in range(3)}|{e for e,z in zip(pairs,bits) if z}
  perms=[p for p in permutations(range(3)) if all((i,p[i]) in E for i in range(3))]
  for i in range(3):
   left=any((i,j) in E for j in range(3) if j!=i)
   right=any((j,i) in E for j in range(3) if j!=i)
   reroute=any(p[i]!=i for p in perms)
   hist[left,right,reroute]+=1
   if left and right and not reroute and w is None:w={'edges':sorted(E),'incumbent':i}
 return {'networks':64,'incumbent_cases':192,'histogram':[dict(left_option=l,right_option=r,global_rematching=g,count=n) for (l,r,g),n in sorted(hist.items())],'false_local_certificate':hist[True,True,False],'witness':w}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
