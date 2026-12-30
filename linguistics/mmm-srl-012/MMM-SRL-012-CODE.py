from itertools import combinations
from collections import Counter,defaultdict
def solve():
 g=defaultdict(set);cases=defaultdict(list)
 for pos in combinations(range(8),4):
  s="".join("A" if k in pos else "B" for k in range(8));b=Counter(s[i:i+2] for i in range(7));k=(s[0],s[-1],*(b[x] for x in ("AA","AB","BA","BB")))
  v=len({s[i:i+3] for i in range(6)});g[k].add(v);cases[k].append((s,v))
 amb={k:v for k,v in g.items() if len(v)>1};k=min(amb)
 return {"sequences":70,"summary_classes":len(g),"ambiguous_classes":len(amb),"example_summary":list(k),"trigram_richness":sorted(amb[k]),"witnesses":[{"sequence":next(s for s,t in cases[k] if t==v),"richness":v} for v in sorted(amb[k])]}

if __name__=="__main__":
 import json
 print(json.dumps(solve(),sort_keys=True,indent=2))
