import json,collections
d=json.load(open('MMM-SRF-007-RESULTS.json'));hist=collections.Counter();by=collections.defaultdict(collections.Counter)
for a in range(64):
 if a.bit_count()!=3:continue
 for b in range(64):
    if b.bit_count()!=3:continue
    # boolean matrix product; independently count shared nonempty middle columns/rows
    has=lambda i,j:any(a>>(3*i+k)&1 and b>>(2*k+j)&1 for k in range(3))
    n=sum(has(i,j) for i in range(2) for j in range(2))
    k=sum(any(a>>(3*i+m)&1 for i in range(2)) and any(b>>(2*m+j)&1 for j in range(2)) for m in range(3))
    hist[n]+=1;by[k][n]+=1
assert {str(k):v for k,v in hist.items()}==d['reachable_endpoint_pair_histogram']
assert {str(k):{str(c):n for c,n in v.items()} for k,v in by.items()}==d['by_active_intermediary_count']
assert sum(hist.values())==400
print('PASS: 400 independent Boolean matrix products')
