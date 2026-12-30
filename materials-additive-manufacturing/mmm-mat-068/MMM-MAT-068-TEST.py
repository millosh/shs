from itertools import combinations
from runpy import run_path
from pathlib import Path
m=run_path(str(Path(__file__).with_name('MMM-MAT-068-CODE.py')))
a={s:(k,v) for k,v,s in m['cases']()}
def check(s):
 todo=set(s);q=[todo.pop()]
 while q:
  x=q.pop();r,c=divmod(x,4)
  n={4*i+j for i,j in ((r+1,c),(r-1,c),(r,c+1),(r,c-1)) if 0<=i<4 and 0<=j<4}
  u=n&todo;todo-=u;q.extend(u)
 return not todo
def solid(s):
 for i in range(4):
  for t in ([int(4*i+j in s) for j in range(4)],[int(4*j+i in s) for j in range(4)]):
   if sum(t[j] and (j==0 or not t[j-1]) for j in range(4))>1:return False
 return True
for t in combinations(range(16),6):
 if not check(t):continue
 s=set(t)
 best=max(len(u) for n in range(1,7) for u in combinations(t,n) if check(u) and solid(set(u)))
 p=sum(not(0<=i<4 and 0<=j<4 and 4*i+j in s) for x in s for r,c in [divmod(x,4)] for i,j in [(r+1,c),(r-1,c),(r,c+1),(r,c-1)])
 r,c=zip(*(divmod(x,4) for x in t))
 assert a.pop(tuple(divmod(x,4) for x in t))==((p,max(r)-min(r)+1,max(c)-min(c)+1),6-best)
assert not a
print('PASS 496 connected masks via flood-fill and independent run-start subset oracle')
