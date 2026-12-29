"""Artificial null-event overlap across four anonymous marker comparisons."""
from itertools import product
from collections import Counter
from fractions import Fraction as F
import json
def calculate():
 h=Counter(len(set(a)) for a in product(range(6),repeat=4))
 return dict(profiles=6**4,marginal_flag_rate='1/6',histogram={str(k):h[k] for k in sorted(h)},family_risk_min='1/6',family_risk_max='2/3',independent_reference=str(1-F(5,6)**4),below_independent=sum(v for k,v in h.items() if F(k,6)<1-F(5,6)**4),above_independent=sum(v for k,v in h.items() if F(k,6)>1-F(5,6)**4))
if __name__=='__main__':print(json.dumps(calculate(),indent=2,sort_keys=True))
