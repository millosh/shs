"""Finite labeled connected graph invariant audit."""
from itertools import combinations,permutations
from collections import defaultdict,Counter
import json
V=range(6);E=list(combinations(V,2));PERM=[(p,(-1)**sum(p[i]>p[j] for i in range(5) for j in range(i+1,5))) for p in permutations(range(5))]
def treecount(es):
 L=[[0]*6 for _ in V]
 for u,v in es:L[u][u]+=1;L[v][v]+=1;L[u][v]-=1;L[v][u]-=1
 return sum(s*L[0][p[0]]*L[1][p[1]]*L[2][p[2]]*L[3][p[3]]*L[4][p[4]] for p,s in PERM),tuple(sorted(L[i][i] for i in V))
def solve():
 groups=defaultdict(Counter);w={}
 for es in combinations(E,7):
  t,d=treecount(es)
  if not t:continue
  s=set(es);tri=sum({(a,b),(a,c),(b,c)}<=s for a,b,c in combinations(V,3))
  key=str(d)+';'+str(tri);groups[key][t]+=1;w.setdefault((key,t),es)
 rows=[{'key':key,'tree_histogram':dict(sorted(c.items()))} for key,c in sorted(groups.items())]
 k=next(k for k,c in sorted(groups.items()) if len(c)>1);lo,hi=min(groups[k]),max(groups[k])
 return {'all_graphs':6435,'connected_graphs':sum(sum(c.values()) for c in groups.values()),'classes':len(groups),'ambiguous_classes':sum(len(c)>1 for c in groups.values()),'rows':rows,'witness':{'key':k,'low':lo,'high':hi,'low_edges':w[k,lo],'high_edges':w[k,hi]}}
if __name__=='__main__':print(json.dumps(solve(),sort_keys=True,indent=2))
