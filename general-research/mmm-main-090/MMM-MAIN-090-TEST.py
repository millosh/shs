import importlib.util,itertools,collections
s=importlib.util.spec_from_file_location('m','MMM-MAIN-090-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
# Separate edge-cover theorem oracle: maximal disjoint-pair matching + remaining vertices.
groups=collections.defaultdict(set);counts=collections.Counter()
for bits in range(1<<15):
    if bits.bit_count()!=6:continue
    es=[e for j,e in enumerate(m.E) if bits>>j&1]
    ds=tuple(sum(v in e for e in es) for v in range(6))
    if 0 in ds:continue
    match=max(k for k in range(4) if any(len(set(sum(c,())))==2*k for c in itertools.combinations(es,k)))
    k=6-match
    assert m.cover(es)==k
    counts[k]+=1;groups[ds].add(k)
r=m.census();assert r['histogram']==dict(counts)
assert r['degree_classes']==len(groups) and r['ambiguous_classes']==sum(len(v)>1 for v in groups.values())
assert r['maximum_gap']==max(max(v)-min(v) for v in groups.values())
print('PASS: all eligible graphs checked against independent maximum-matching formula; class census and maximum gap verified.')
