"""Independent cut-position composition and labelled draw enumeration."""
import json,itertools,collections
r=json.load(open('MMM-MICRO-028-RESULTS.json'));spectra=set()
for a,b,c in itertools.combinations(range(1,12),3):spectra.add(tuple(sorted((a,b-a,c-b,12-c))))
d=collections.defaultdict(set)
for x in spectra:
    pop=[i for i,n in enumerate(x) for _ in range(n)]
    draws=list(itertools.combinations(range(12),4));assert len(draws)==r['denominator']
    d[sum(v*v for v in x)].add(sum(len({pop[j] for j in t})==4 for t in draws))
assert len(spectra)==r['spectra'] and {str(k):sorted(v) for k,v in d.items()}=={k:v['successful_subsets'] for k,v in r['classes'].items()}
print('PASS: labelled draw oracle for all finite spectra and pair-match classes')
