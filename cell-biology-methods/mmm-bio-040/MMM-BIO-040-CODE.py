"""Synthetic paired-sign inference under unobserved matching, no biological observations."""
from itertools import permutations
from collections import Counter
from fractions import Fraction as F
from math import comb
import json
x=tuple(range(0,18,2)); ys=tuple(range(1,18,2))
counts=Counter();witness={}
for y in permutations(ys):
    k=sum(b>a for a,b in zip(x,y));counts[k]+=1;witness.setdefault(k,y)
def p(k): return min(F(1), F(2*sum(comb(9,j) for j in range(min(k,9-k)+1)),2**9))
print(json.dumps({'x':x,'unlinked_y':ys,'mean_change':str(F(sum(ys)-sum(x),9)),'histogram':[{'positive':k,'permutations':counts[k],'exact_two_sided_p':str(p(k)),'witness_y':witness[k]} for k in sorted(counts)],'significant_negative':sum(counts[k] for k in counts if k<5 and p(k)<=F(1,20)),'significant_positive':sum(counts[k] for k in counts if k>=5 and p(k)<=F(1,20))},indent=2))
