import json,sys,subprocess
r=json.loads(subprocess.check_output([sys.executable,'MMM-SRF-017-CODE.py']))
c=[47,40,50,18];assert c==r['overlap_counts'] and sum(c)==155
# Independent bound: q multiple-membership items hold at most sum(min(q,c_i));
# others at most n-q memberships. Upper 2q<=155. Witness arrays via independent greedy bipartite realization.
for n in (85,86):
 lo=min(q for q in range(n+1) if sum(min(q,k) for k in c)+n-q>=155)
 hi=min(n,155//2)
 b=r['bounds_by_Pcinja_universe'][str(n)];assert (b['min'],b['max'])==(lo,hi)
 for expected,h in zip((lo,hi),b['witness_degree_histograms']):
  remaining=c[:];rows=[]
  for j in range(4,-1,-1):
   for _ in range(h[j]):
    ids=sorted(range(4),key=lambda i:(-remaining[i],i))[:j]
    assert all(remaining[i]>0 for i in ids)
    for i in ids:remaining[i]-=1
    rows.append(ids)
  assert remaining==[0]*4 and len(rows)==n and sum(len(a)>=2 for a in rows)==expected
print('PASS: independent capacity inequality, upper allocation bound and constructive endpoint realizations.')
