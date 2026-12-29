"""Independent column-capacity recursion; current via stationary flux and explicit two-step multiplication."""
import json
from itertools import combinations_with_replacement
from collections import Counter,defaultdict
j=json.load(open('MMM-BIO-022-RESULTS.json'));g=defaultdict(Counter)
def rec(M,col):
 i=len(M)
 if i==4:
  if any(col):return
  d=tuple(sum(row[k]*M[k][r] for k in range(4)) for r,row in enumerate(M))
  # For uniform stationary law and P=M/4, summed absolute unordered pair flux times 16.
  total=sum(abs(M[a][b]-M[b][a]) for a in range(4) for b in range(4))//2
  g[str(d)][str(total)]+=1;return
 for a,b in combinations_with_replacement([z for z in range(4) if z!=i],2):
  row=[0]*4;row[i]=2;row[a]+=1;row[b]+=1
  new=[v-u for v,u in zip(col,row)]
  if min(new)>=0:rec(M+[row],new)
rec([],[4]*4)
assert {r['diag2_numerator']:r['current_numerator_histogram'] for r in j['rows']}==g
assert j['matrices']==sum(sum(v.values()) for v in g.values()) and j['classes']==len(g)
assert j['different_current_classes']==sum(len(v)>1 for v in g.values()) and j['reversible_and_nonreversible_classes']==sum('0' in v and len(v)>1 for v in g.values())
print('PASS: independent capacity recursion; full diagonal/current histograms; mixed class count')
