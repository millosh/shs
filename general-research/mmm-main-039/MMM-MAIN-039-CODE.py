"""Synthetic annotator agreement vs reference accuracy; no private language corpus."""
from itertools import product
from fractions import Fraction as F
import json
T=(0,0,1,1)
def stats(a,b):
    pa=F(sum(x==y for x,y in zip(a,b)),4)
    p=F(sum(a),4);q=F(sum(b),4);pe=p*q+(1-p)*(1-q)
    return pa,None if pe==1 else (pa-pe)/(1-pe),F(sum(x==y for x,y in zip(a,T)),4),F(sum(x==y for x,y in zip(b,T)),4)
def run():
    labels=list(product((0,1),repeat=4))
    rows=[stats(a,b) for a,b in product(labels,repeat=2)]
    perfect=[r for r in rows if r[1]==1]
    return {'pairs':len(rows),'kappa_one_pairs':len(perfect),'accuracy_a_values':sorted({str(r[2]) for r in perfect}),'accuracy_min':str(min(r[2] for r in perfect)),'accuracy_max':str(max(r[2] for r in perfect)),
    'faithful':list(map(str,stats(T,T))),'inverted':list(map(str,stats(tuple(1-x for x in T),tuple(1-x for x in T))))}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
