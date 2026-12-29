import runpy
from fractions import Fraction
from collections import defaultdict
m=runpy.run_path('MMM-BIO-026-CODE.py'); R=m['run']();ref=m['REF'];g=defaultdict(set)
for b in range(32768):
 s=[i for i in range(15) if b&(1<<i)]; p={i:i for i in s}
 def root(i):
  while p[i]!=i:i=p[i]
  return i
 for i in s:
  for j in s:
   if abs(i//5-j//5)+abs(i%5-j%5)==1:p[root(i)]=root(j)
 c=len({root(i) for i in s}); assert c==m['count'](s)
 q=Fraction(sum(i in ref for i in s),8+sum(i not in ref for i in s));g[q].add(c)
assert len(g)==R['iou_classes'] and sum(len(v)>1 for v in g.values())==R['ambiguous_classes'] and max(max(v)-min(v) for v in g.values())==R['max_count_gap']
print('PASS: independent union-find and rational TP/FP denominator on all 32768 masks.')
