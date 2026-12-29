"""Independent DFS low-link articulation analysis and bitmask scan."""
from collections import defaultdict,Counter
from pathlib import Path
import json
x=json.loads(Path('MMM-MAT-041-RESULTS.json').read_text());h=defaultdict(Counter);total=0
for mask in range(1<<16):
 if mask.bit_count()!=8:continue
 total+=1
 s=[i for i in range(16) if mask>>i&1]
 E={i:[j for j in s if (i//4==j//4 and abs(i-j)==1) or abs(i-j)==4] for i in s}
 seen={};low={};cut=set()
 def dfs(i,p=None):
  seen[i]=low[i]=len(seen);children=0
  for j in E[i]:
   if j==p:continue
   if j in seen:low[i]=min(low[i],seen[j]);continue
   children+=1;dfs(j,i);low[i]=min(low[i],low[j])
   if p is not None and low[j]>=seen[i]:cut.add(i)
  if p is None and children>1:cut.add(i)
 dfs(s[0])
 if len(seen)<8:continue
 rr=[i//4 for i in s];cc=[i%4 for i in s]
 p=32-sum(map(len,E.values()));h[p,max(rr)-min(rr)+1,max(cc)-min(cc)+1][len(cut)]+=1
assert total==x['total_masks']
assert h=={(r['perimeter'],r['height'],r['width']):Counter({int(k):v for k,v in r['cut_histogram'].items()}) for r in x['rows']}
assert sum(sum(c.values()) for c in h.values())==x['connected']
assert sum(0 in c and len(c)>1 for c in h.values())==x['mixed_robust_classes']
assert sum(len(c)>1 for c in h.values())==x['variable_cut_classes']
print('PASS: independent DFS low-link articulation counts; all connected mask classes')
