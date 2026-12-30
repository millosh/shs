from itertools import combinations
from collections import defaultdict,Counter
def connected(s):
 seen={min(s)}
 while True:
  nxt=seen|{b for a in seen for b in s if abs(a//4-b//4)+abs(a%4-b%4)==1}
  if nxt==seen:return seen==s
  seen=nxt
def solve():
 g=defaultdict(set);cases=defaultdict(list);n=0
 for t in combinations(range(16),6):
  s=set(t)
  if not connected(s):continue
  n+=1;p=4*len(s)-2*sum(abs(a//4-b//4)+abs(a%4-b%4)==1 for a,b in combinations(t,2))
  spans=(max(x//4 for x in s)-min(x//4 for x in s)+1,max(x%4 for x in s)-min(x%4 for x in s)+1)
  z=min(len({4*(3-x//4)+x%4 for x in s}-s),len({4*(x//4)+3-x%4 for x in s}-s))
  k=(p,*spans);g[k].add(z);cases[k].append((t,z))
 amb={k:v for k,v in g.items() if len(v)>1};k=min(amb)
 return {"connected_masks":n,"summary_classes":len(g),"ambiguous_classes":len(amb),"first_ambiguous_perimeter_spans":list(k),"completion_costs":sorted(amb[k]),"witnesses":[{"cells":list(next(t for t,z in cases[k] if z==v)),"additions":v} for v in sorted(amb[k])]}

if __name__=="__main__":
 import json
 print(json.dumps(solve(),sort_keys=True,indent=2))
