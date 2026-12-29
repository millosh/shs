from fractions import Fraction as F
import json
d=json.load(open('MMM-BIO-027-RESULTS.json'))
for a,b,k,u,v,p,q in d['records']:
    s=a+b
    assert F(v)-F(u)==F((k-1)*(a-b),(s+2)*(k*s+2))
    assert F(p)==F(q)==F(10*a+s,12*s)
    assert (u==v)==(a==b)
assert d['fixtures']==72 and d['raw_scale_changes']==60 and d['normalized_scale_changes']==0
print('PASS: 72 algebraic difference and exact invariance checks')
