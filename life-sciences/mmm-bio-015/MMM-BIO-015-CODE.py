"""Artificial positive component quantities, no actual sequencing data."""
from itertools import product
from fractions import Fraction as F
from collections import Counter
import json
def sign(x):return (x>0)-(x<0)
def calculate():
    hist=Counter();witness={}
    for a,b,r,c,d in product(range(1,6),repeat=5):
        true=sign(b-a);share=sign(F(b,b+r+d)-F(a,a+r+c));ratio=sign(F(b,r)-F(a,r))
        hist[true,share,ratio]+=1
        if true!=share and (true,share) not in witness:
            witness[true,share]=[a,b,r,c,d]
    return {'profiles':sum(hist.values()),'histogram':{','.join(map(str,k)):v for k,v in sorted(hist.items())},
       'share_discordant':sum(v for (t,s,h),v in hist.items() if t!=s),
       'strict_reversals':sum(v for (t,s,h),v in hist.items() if t*s<0),
       'unchanged_apparent_change':sum(v for(t,s,h),v in hist.items() if t==0 and s!=0),
       'reference_ratio_discordant':sum(v for(t,s,h),v in hist.items() if t!=h),
       'witnesses':{','.join(map(str,k)):v for k,v in sorted(witness.items())}}
if __name__=='__main__':print(json.dumps(calculate(),indent=2,sort_keys=True))
