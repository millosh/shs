"""Synthetic three-category draw model. Exact independently sampled depth two."""
from itertools import product,combinations_with_replacement
from collections import defaultdict
from fractions import Fraction as F
import json
def pmf(c):
    d=defaultdict(int)
    for a,b in product(range(3),repeat=2): d[(1<<a)|(1<<b)]+=c[a]*c[b]
    return d
def moments(a,b):
    ei=eu=ej=F(0)
    for x,w in pmf(a).items():
        for y,v in pmf(b).items():
            i=(x&y).bit_count();u=(x|y).bit_count();p=F(w*v,6**4)
            ei+=p*i;eu+=p*u;ej+=p*F(i,u)
    return ej,ei/eu
def table():
    cs=[(a,b,6-a-b) for a in range(1,5) for b in range(1,6-a) if 6-a-b>0]
    pairs=list(combinations_with_replacement(cs,2));m=[moments(a,b) for a,b in pairs]
    rev=[(i,j) for i in range(len(m)) for j in range(i+1,len(m)) if (m[i][0]-m[j][0])*(m[i][1]-m[j][1])<0]
    return {'compositions':len(cs),'pairs':len(pairs),'strict_rank_reversals':len(rev),'unequal_estimands':sum(a!=b for a,b in m),'witness':[{ 'a':pairs[i][0],'b':pairs[i][1],'expected_J':str(m[i][0]),'ratio_expected':str(m[i][1])} for i in rev[0]] if rev else None}
if __name__=='__main__':print(json.dumps(table(),indent=2))
