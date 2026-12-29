import itertools,collections,json
d=json.load(open('MMM-MICRO-025-RESULTS.json'));h=collections.Counter()
pairs=[m for m in range(16) if m.bit_count()==2]
for xs in itertools.product(pairs,repeat=4):
 if xs[0]|xs[1]|xs[2]|xs[3]!=15:continue
 # minimum is smallest hitting set; maximum is size of largest distinct-label matching
 lo=min(m.bit_count() for m in range(16) if all(m&x for x in xs))
 hi=max(k for k in range(5) if any(all(xs[i]&(1<<j) for i,j in zip(obs,labels)) for obs in itertools.combinations(range(4),k) for labels in itertools.permutations(range(4),k)))
 h[f'{lo}-{hi}']+=1
assert dict(h)==d['feasible_richness_interval_histogram'] and sum(h.values())==d['full_union_fixtures']
print('PASS: independent bitmask hitting-set and matching extrema for all full-union fixtures')
