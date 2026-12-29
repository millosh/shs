"""5-cell decorative digital masks in 4x4; edge vs corner adjacency and minimum cell additions."""
from itertools import combinations
from collections import Counter
import json
cells=set(range(16))
def nbr(i,d):
 r,c=divmod(i,4)
 return {j for j in cells if j!=i and (abs(j//4-r)+abs(j%4-c)==1 if d==4 else max(abs(j//4-r),abs(j%4-c))==1)}
N={d:[nbr(i,d) for i in range(16)] for d in (4,8)}
def components(s,d):
 s=set(s);n=0
 while s:
  v={min(s)}
  while True:
   a=v|set().union(*(N[d][i]&s for i in v))
   if a==v:break
   v=a
  s-=v;n+=1
 return n
def run():
 h=Counter();w={};n=0
 for c in combinations(range(16),5):
  s=set(c)
  if components(s,8)!=1:continue
  n+=1;k=components(s,4)
  for add in range(5):
   found=next((a for a in combinations(sorted(cells-s),add) if components(s|set(a),4)==1),None)
   if found is not None:break
  assert found is not None
  h[k,add]+=1;w.setdefault((k,add),dict(mask=c,added=found))
 return {'total_masks':4368,'eight_connected':n,'four_connected':sum(v for (k,a),v in h.items() if k==1),'histogram':[dict(edge_components=k,min_added=a,count=v) for (k,a),v in sorted(h.items())],'witnesses':[dict(edge_components=k,min_added=a,**w[k,a]) for k,a in sorted(h)],'max_added':max(a for k,a in h)}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
