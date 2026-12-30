from itertools import combinations
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MAT-069-CODE.py')))
a={t:(k,p,q) for k,p,q,t in m['cases']()}
for ids in combinations(range(16),6):
 t=tuple(divmod(i,4) for i in ids);s=set(t);visited={t[0]};q=[t[0]]
 while q:
  x,y=q.pop()
  for n in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)]:
   if n in s-visited:visited.add(n);q.append(n)
 if visited!=s:continue
 w=max(x for x,y in s)-min(x for x,y in s)+1;h=max(y for x,y in s)-min(y for x,y in s)+1
 p=sum(n not in s for x,y in s for n in [(x+1,y),(x-1,y),(x,y+1),(x,y-1)])
 diffs={abs(x-u) for x,y in s for u,v in s if y==v and x!=u}
 pair=min(k for k in range(1,w+1) if k not in diffs)
 periodic=min(k for k in range(1,w+1) if all(d%k for d in diffs))
 assert a.pop(t)==((p,w,h),pair,periodic)
assert not a
print('PASS all connected masks via flood fill, exposed neighbors and pairwise difference divisibility')
