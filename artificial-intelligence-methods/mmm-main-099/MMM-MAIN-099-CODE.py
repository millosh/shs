from itertools import product
from fractions import Fraction as F
from collections import defaultdict
import json
S=(1,2,4)
def run():
 g=defaultdict(list);h=defaultdict(set)
 for q in product((0,1),repeat=7):
  a,b,c=sum(q[:1]),sum(q[1:3]),sum(q[3:]);v=(a,b,c)
  macro=sum(F(x,n) for x,n in zip(v,S))/3;full=sum(x==n for x,n in zip(v,S))
  g[sum(q)].append((macro,full,v));h[sum(q),macro].add(full)
 k=max(g,key=lambda k:max(x[0] for x in g[k])-min(x[0] for x in g[k]));lo=min(g[k]);hi=max(g[k])
 return {'vectors':128,'micro_classes':len(g),'mixed_macro_classes':sum(len({x[0] for x in v})>1 for v in g.values()),'max_macro_gap':str(hi[0]-lo[0]),'witness_passes':k,'low':[str(lo[0]),lo[1],lo[2]],'high':[str(hi[0]),hi[1],hi[2]],'joint_classes':len(h),'joint_mixed_all_pass_families':sum(len(v)>1 for v in h.values())}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
