"""Anonymous strictly positive compositional distances with a common additional category."""
from itertools import product,combinations
from fractions import Fraction as F
import json
def d(x):
 return sum((F(v)-F(sum(x),len(x)))**2 for v in x)
def solve():
 xs=list(product(range(-2,3),repeat=3));cnt={'strict_3d_pairs':0,'reversed':0,'tied_after':0,'same_order':0};w=None
 for a,b in combinations(xs,2):
  da,db=d(a),d(b)
  if da==db:continue
  if da>db:a,b,da,db=b,a,db,da
  ea,eb=d((*a,0)),d((*b,0));cnt['strict_3d_pairs']+=1
  k='reversed' if ea>eb else 'tied_after' if ea==eb else 'same_order';cnt[k]+=1
  if k=='reversed' and w is None:w={'exponents_nearer':a,'exponents_farther':b,'d3_squared':[str(da),str(db)],'d4_squared':[str(ea),str(eb)]}
 return {'exponent_vectors':len(xs),'counts':cnt,'witness':w}
if __name__=='__main__':print(json.dumps(solve(),sort_keys=True,indent=2))
