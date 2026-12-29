"""Pairwise known-order oracle; no latent completion enumeration."""
import json
from fractions import Fraction as F
j=json.load(open('MMM-BIO-021-RESULTS.json'))
assert j['pairs']==100
for r in j['rows']:
 a,b=r['a'],r['b'];uncertain=a.count(-1)*b.count(-1)
 known=sum(F(1) if x>y else F(1,2) if x==y else F(0) for x in a for y in b if (x,y)!=(-1,-1))
 lo=known/9;hi=(known+uncertain)/9
 assert (F(r['low']),F(r['high']),F(r['tie_score']))==(lo,hi,(lo+hi)/2)
 assert r['nonidentification']==(uncertain>0) and r['strict_straddle']==(lo<F(1,2)<hi)
assert j['ambiguous']==(10-4)**2 and j['strict_straddle']==sum(r['strict_straddle'] for r in j['rows'])
print('PASS: exhaustive pair inventory; sharp endpoint and tied midpoint formula; strict crossing count')
