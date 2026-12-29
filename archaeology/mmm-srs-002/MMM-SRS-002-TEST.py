import importlib.util
from collections import Counter
s=importlib.util.spec_from_file_location('m','MMM-SRS-002-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
d={(0,0,0):1}
for i in range(5):
 e=Counter()
 for (mask,a,c),n in d.items():
  for j in range(5):
   if not mask>>j&1:e[mask|1<<j,a+int(i<j),c+int(abs(i-j)<=1)]+=n
 d=e
h=Counter({a:sum(n for (mask,b,c),n in d.items() if a==b) for a in range(5)})
r=m.census();assert dict(h)==r['order_histogram'] and sum(d.values())==r['couplings'] and len(d)==r['joint_classes']
assert {c:sum(n for (mask,a,b),n in d.items() if b==c) for c in range(6)}==r['near_histogram']
print('PASS independent masked assignment dynamic programming')
