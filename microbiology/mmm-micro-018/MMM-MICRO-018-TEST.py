import json
from itertools import product
from fractions import Fraction as F
j=json.load(open('MMM-MICRO-018-RESULTS.json'))
# Pairwise log contrasts identity: n times squared centered distance.
def pw(x):return F(sum((a-b)**2 for i,a in enumerate(x) for b in x[i+1:]),len(x))
v=[(a,pw(a),pw((*a,0))) for a in product(range(-2,3),repeat=3)]
c={'strict_3d_pairs':0,'reversed':0,'tied_after':0,'same_order':0}
for a,s,t in v:
 for b,u,w in v:
  if s>=u:continue
  c['strict_3d_pairs']+=1;c['reversed' if t>w else 'tied_after' if t==w else 'same_order']+=1
assert c==j['counts'] and len(v)==j['exponent_vectors']
w=j['witness'];a,b=w['exponents_nearer'],w['exponents_farther'];assert pw(a)<pw(b) and pw((*a,0))>pw((*b,0))
assert all(t>=s for _,s,t in v)
print('PASS: pairwise-contrast oracle; reversal witness; subcomposition dominance')
