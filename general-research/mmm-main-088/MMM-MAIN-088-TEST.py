"""Independent unit-token accounting; compute overflow by mass closure."""
from itertools import product
from collections import defaultdict
import json
r=json.load(open('MMM-MAIN-088-RESULTS.json'));g=defaultdict(set)
def calc(p):
 tokens=[]; spent=0
 for rain in p:
  for _ in range(rain):
   if len(tokens)<3:tokens.append(1)
  if tokens:tokens.pop();spent+=1
 return len(tokens),sum(p)-spent-len(tokens),spent
for p in product(range(4),repeat=6):
 s,q,e=calc(p);g[tuple(sorted(p)),s].add(q)
assert len(g)==r['groups'] and sum(len(v)>1 for v in g.values())==r['runoff_ambiguous_groups']
assert max(max(v)-min(v) for v in g.values())==r['max_runoff_gap']
w=r['witness']
for row in (w['low'],w['high']):
 p,q,e=row;assert calc(p)==(w['final_storage'],q,e)
print('PASS: independent unit-token storage, mass closure, exhaustive groups and witnesses')
