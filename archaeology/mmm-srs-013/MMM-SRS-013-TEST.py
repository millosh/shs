"""Independent discrete-time construction and pigeonhole lower-bound oracle."""
from collections import Counter
from fractions import Fraction
import json
r=json.load(open('MMM-SRS-013-RESULTS.json'))
for v in r['cases']:
    H,L=v['horizon_years'],v['stipulated_lifetime']
    for key,peak in [('balanced_counts',v['minimum_peak']),('clustered_counts',v['maximum_peak'])]:
        starts=[i*L for i,n in enumerate(v[key]) for _ in range(n)]
        occ=[sum(s<=t<s+L for s in starts) for t in range(H)]
        assert len(starts)==700 and max(occ)==peak and Fraction(sum(occ),H)==Fraction(v['mean_concurrency'])
    assert H*(v['minimum_peak']-1)<700*L<=H*v['minimum_peak']
print('PASS: year-by-year occupancy and exact lower bound in four fixtures')
