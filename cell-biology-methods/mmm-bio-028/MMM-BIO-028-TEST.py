from math import comb
import json
from fractions import Fraction
d=json.load(open('MMM-BIO-028-RESULTS.json')); n=8;total=both=0
for a in range(2,7):
 for b in range(2,7):
  lo=max(0,a+b-n);hi=min(a,b);freq={k:comb(a,k)*comb(n-a,b-k) for k in range(lo,hi+1)}
  assert sum(freq.values())==comb(n,b); total+=sum(freq.values())
  both+=n*lo<a*b<n*hi
  if a==b==4:
   assert {str(k):v for k,v in freq.items()}==d['balanced_fixture']['overlap_counts']
   assert str(Fraction(freq[0]+freq[4],sum(freq.values())))==d['balanced_fixture']['two_sided_extreme_probability']
assert total==d['pairing_assignments'] and both==d['sign_classes']['both_signs']==25
print('PASS exact combinatorial hypergeometric oracle, Frechet limits and sign classification.')
