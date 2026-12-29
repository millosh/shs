import json,itertools,collections
d=json.load(open('MMM-MAIN-101-RESULTS.json'));h=collections.Counter()
for es in itertools.combinations(list(itertools.combinations(range(5),2)),4):
    # independent maximum mutually nonadjacent surviving vertex set
    masks=[(1<<a)|(1<<b) for a,b in es]
    alpha=max(s.bit_count() for s in range(32) if all(s&m!=m for m in masks))
    h[5-alpha]+=1
assert dict(h)=={int(k):v for k,v in d['minimum_withdrawals_histogram'].items()}
assert sum(h.values())==210 and set(h)=={1,2,3}
print('PASS: 210 independent survivor-set oracles')
