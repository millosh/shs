"""Independent Laplace transfer polynomial coefficient oracle."""
import json
from fractions import Fraction as F
from pathlib import Path
x=json.loads(Path('MMM-MAIN-082-RESULTS.json').read_text())
keys=set()
for r in x['rows']:
 a,b,c=r['R']; u,v=r['C']; R=a+b+c
 # reciprocal transfer H(s)=1/(R+sB+s²D)
 B=u*a*(b+c)+v*c*(a+b)
 assert F(r['steady'])==F(1,R)
 assert F(r['normalized_delay'])==F(B,R) and F(r['integrated_deficit'])==F(B,R*R)
 keys.add((a,b,c,u,v))
assert len(keys)==12 and len(x['rows'])==12
assert F(x['minimum_delay'])==min(F(r['normalized_delay']) for r in x['rows'])
assert F(x['maximum_delay'])==max(F(r['normalized_delay']) for r in x['rows'])
print('PASS: independent transfer polynomial moment; all 12 cases and extrema')
