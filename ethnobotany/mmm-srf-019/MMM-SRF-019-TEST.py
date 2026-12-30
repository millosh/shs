from fractions import Fraction as F
import json
r=json.load(open('MMM-SRF-019-RESULTS.json'))
N=825;m=83
# recurrence in n; exact probability that n specified entries absent
p=[F(1)]
for n in range(1,747):p.append(p[-1]*F(max(0,N-m-n+1),N-n+1))
delta=[a-b for a,b in zip(p,p[1:])]
assert all(a>=b for a,b in zip(delta,delta[1:]))
lo=80-p[746]-79*p[1];hi=80-25*p[11]-55*p[10]
assert r['minimum_expected']==float(lo) and r['maximum_expected']==float(hi) and r['inside_expected_range']==(lo<=41<=hi)
print('PASS exact exclusion recurrence and concavity exchange bound')
