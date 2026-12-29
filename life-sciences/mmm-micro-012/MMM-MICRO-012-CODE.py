"""Anonymous two-component composition with uncertain relative observation efficiency."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
import json
def sign(x):return (x>1)-(x<1)
def calculate():
 g=defaultdict(set)
 for a,b,e,f in product(range(1,6),range(1,6),range(1,4),range(1,4)):
    g[F(a*e,b*f)].add(F(a,b))
 rows=[]
 for q,rs in sorted(g.items()):
    signs=sorted({sign(x) for x in rs})
    rows.append(dict(observed=str(q),true_ratios=len(rs),signs=signs,strictly_identified=signs in ([-1],[1]),reversal_possible=sign(q)!=0 and -sign(q) in signs))
 return dict(profiles=225,observed_ratios=len(rows),ambiguous_direction=sum(len(x['signs'])>1 for x in rows),strict_direction_identified=sum(x['strictly_identified'] for x in rows),reversal_possible=sum(x['reversal_possible'] for x in rows),rows=rows)
if __name__=='__main__':print(json.dumps(calculate(),indent=2,sort_keys=True))
