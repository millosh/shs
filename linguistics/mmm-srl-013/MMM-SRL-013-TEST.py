"""Alternate form-position allocation and bipartite incidence oracle."""
import itertools,collections,json
r=json.load(open('MMM-SRL-013-RESULTS.json'));d=collections.defaultdict(set);n=0
for a in itertools.combinations(range(9),3):
    rem=set(range(9))-set(a)
    for b in itertools.combinations(sorted(rem),3):
        c=rem-set(b);n+=1
        degrees=[len({i//3 for i in p}) for p in (a,b,c)]
        d[sum(degrees)].add(sum(k>1 for k in degrees))
assert n==r['assignments'] and {str(k):sorted(v) for k,v in d.items()}=={k:v['ambiguous_forms'] for k,v in r['classes'].items()}
print('PASS: independent allocation and incidence degree oracle')
