"""Synthetic equal-depth anonymous counts, Hill numbers q=0 and 2."""
from itertools import product
from fractions import Fraction
import json
def run():
    vectors=[x for x in product(range(13),repeat=4) if sum(x)==12]
    values=[(x,sum(a>0 for a in x),Fraction(144,sum(a*a for a in x))) for x in vectors]
    d=dict(pairs=0,strict_reversal=0,same_richness_different_N2=0,same_N2_different_richness=0,strict_agreement=0,both_tied=0)
    witness=None
    for x,r,s in values:
        for y,u,v in values:
            d["pairs"]+=1
            if (r-u)*(s-v)<0:
                d["strict_reversal"]+=1
                if witness is None:witness=[{"counts":x,"N0":r,"N2":str(s)},{"counts":y,"N0":u,"N2":str(v)}]
            elif (r-u)*(s-v)>0:d["strict_agreement"]+=1
            elif r==u and s!=v:d["same_richness_different_N2"]+=1
            elif r!=u and s==v:d["same_N2_different_richness"]+=1
            else:d["both_tied"]+=1
    return {"vectors":len(vectors),"counts":d,"witness":witness}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
