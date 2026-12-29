"""Independent combinatorial oracle: reduced squares, label permutations and row permutations."""
import json
from itertools import permutations
from collections import Counter
from pathlib import Path
j=json.loads(Path('MMM-MAIN-074-RESULTS.json').read_text())
# Fix top row and first column; fill remaining cells by recursive exclusion.
g=[[0,1,2,3],[1,-1,-1,-1],[2,-1,-1,-1],[3,-1,-1,-1]]
reduced=[]
def recur(k):
 if k==9:
  reduced.append(tuple(map(tuple,g)));return
 i,h=divmod(k,3);i+=1;h+=1
 for z in set(range(4))-set(g[i])-set(r[h] for r in g):
  g[i][h]=z;recur(k+1);g[i][h]=-1
recur(0)
assert len(reduced)==4
hist=Counter()
for t in reduced:
 for lab in permutations(range(4)):
  for tail in permutations(range(1,4)):
   rows=[tuple(lab[a] for a in t[i]) for i in (0,*tail)]
   c=sum(any(tuple((a,b))==tuple(row[k:k+2]) for row in rows for k in (0,1,2)) for a in range(4) for b in range(4) if a!=b)
   hist[str(c)]+=1
assert dict(hist)==j['distinct_directed_predecessors_histogram'] and sum(hist.values())==j['ordered_latin_squares']==576
for k,w in j['witnesses'].items():
 assert all(sorted(c)==list(range(4)) for c in zip(*w['rows']))
 assert sum(v>0 for r in w['adjacency_counts'] for v in r)==int(k)
print('PASS: reduced-square count; full-label histogram; witnesses')
