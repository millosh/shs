"""Independent directed adjacency reachability oracle."""
import itertools,collections,json
r=json.load(open('MMM-MAIN-115-RESULTS.json'));d=collections.Counter()
for s in itertools.product(range(5),repeat=5):
    if len(set(s))!=5 or any(i==s[i] for i in range(5)):continue
    reach=[[i==j or s[i]==j for j in range(5)] for i in range(5)]
    for k in range(5):
        for i in range(5):
            for j in range(5):reach[i][j]|=reach[i][k] and reach[k][j]
    parts={frozenset(j for j in range(5) if reach[i][j] and reach[j][i]) for i in range(5)}
    d[','.join(map(str,sorted(map(len,parts))))]+=1
assert dict(d)==r['cycle_type_counts'] and sum(d.values())==r['relations']
print('PASS: exact directed reachability partition and permutation counts')
