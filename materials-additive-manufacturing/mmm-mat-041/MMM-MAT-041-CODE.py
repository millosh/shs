"""4×4 ideal two-dimensional flat decorative mask connectivity under one missing cell."""
from itertools import combinations
from collections import Counter,defaultdict
import json
def nbr(i):
 r,c=divmod(i,4)
 return {j for j in range(16) if abs(j//4-r)+abs(j%4-c)==1}
N=[nbr(i) for i in range(16)]
def connected(s):
 if not s:return False
 seen={min(s)}
 while True:
  q=seen|set().union(*(N[i]&s for i in seen))
  if q==seen:return q==s
  seen=q
def run():
 h=defaultdict(Counter);w={};n=0
 for comb in combinations(range(16),8):
  s=set(comb)
  if not connected(s):continue
  n+=1
  perimeter=32-sum(len(N[i]&s) for i in s)
  rows=[i//4 for i in s];cols=[i%4 for i in s]
  key=(perimeter,max(rows)-min(rows)+1,max(cols)-min(cols)+1)
  cut=sum(not connected(s-{i}) for i in s)
  h[key][cut]+=1;w.setdefault((key,cut),comb)
 amb=[k for k in sorted(h) if 0 in h[k] and len(h[k])>1]
 var=[k for k in sorted(h) if len(h[k])>1];k=var[0];mn,mx=min(h[k]),max(h[k])
 return {'total_masks':12870,'connected':n,'classes':len(h),'mixed_robust_classes':len(amb),'variable_cut_classes':len(var),'rows':[{'perimeter':k[0],'height':k[1],'width':k[2],'cut_histogram':dict(sorted(c.items()))} for k,c in sorted(h.items())],'witness':{'key':k,'low_cut_mask':w[k,mn],'high_cut_mask':w[k,mx],'low_cut_count':mn,'high_cut_count':mx}}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
