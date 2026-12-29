"""Exact finite canonical weights, abstract energy units."""
from itertools import combinations_with_replacement,product
from fractions import Fraction as F
import json
def sign(x):return (x>0)-(x<0)
def calculate():
    triples=list(combinations_with_replacement(range(5),3))
    rows=[]
    for q in (F(1,2),F(1,3)):
        counts=dict(equal_min=0,strict_min=0,reversal=0,weight_tie_with_strict_min=0,equal_min_unequal_weight=0)
        witness=None
        for a,b in product(triples,repeat=2):
            energy=sign(min(b)-min(a));weight=sign(sum(q**v for v in a)-sum(q**v for v in b))
            counts['equal_min']+=energy==0;counts['strict_min']+=energy!=0
            counts['reversal']+=energy*weight==-1;counts['weight_tie_with_strict_min']+=energy!=0 and weight==0
            counts['equal_min_unequal_weight']+=energy==0 and weight!=0
            if energy==1 and weight==-1 and witness is None:
                witness=dict(a=a,b=b,weights=[str(sum(q**v for v in x)) for x in (a,b)])
        rows.append(dict(q=str(q),**counts,witness=witness))
    return dict(profiles=len(triples),ordered_pairs=len(triples)**2,rows=rows)
if __name__=='__main__': print(json.dumps(calculate(),indent=2,sort_keys=True))
