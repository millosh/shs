from fractions import Fraction as F
from itertools import product
from collections import Counter
import json
j=json.load(open('MMM-MAIN-075-RESULTS.json'))
# Closed form convolution, integer time-weighted numerator, rather than recurrence.
ref={}
for u in product((-1,1),repeat=6):
 if sum(u):continue
 tr=[F(sum(u[i]*2**i for i in range(t)),2**(t-1)) for t in range(1,7)]
 ref[u]=tr
assert len(ref)==j['n']==20
assert all(list(map(F,r['state']))==ref[tuple(r['input'])] for r in j['traces'])
assert dict(Counter(str(max(map(abs,x))) for x in ref.values()))==j['peak_histogram']
assert dict(Counter(str(abs(x[-1])) for x in ref.values()))==j['endpoint_histogram']
assert all(ref[tuple(-z for z in u)]==[-v for v in x] for u,x in ref.items())
print('PASS: closed-form traces; both histograms; sign symmetry')
