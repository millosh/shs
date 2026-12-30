import importlib.util
from pathlib import Path
from itertools import product
from math import comb,prod
from collections import Counter
from fractions import Fraction as F
s=importlib.util.spec_from_file_location('q',Path(__file__).with_name('MMM-MICRO-035-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
for p in m.PROFILES:
    h={};den=comb(12,3)
    for q in product(range(4),repeat=3):
        if sum(q)!=3 or any(x>n for x,n in zip(q,p)):continue
        k=sum(x>0 for x in q);unseen=sum(n for n,x in zip(p,q) if not x);h.setdefault(str(k),Counter())[unseen]+=prod(comb(n,x) for n,x in zip(p,q))
    got=m.calc(p);assert sum(sum(x.values()) for x in h.values())==den
    for k,v in h.items():
        assert got[k]['unseen_mass_hist']==v
        assert F(got[k]['conditional_mean'])==sum(F(u*w,9) for u,w in v.items())/sum(v.values())
        assert list(map(F,got[k]['next_discovery_range']))==[F(min(v),9),F(max(v),9)]
    # Expected next-draw increment equals difference of richness at sizes 4 and 3.
    e=lambda d:sum(1-F(comb(12-n,d),comb(12,d)) for n in p)
    assert sum(F(sum(v.values()),den)*F(got[k]['conditional_mean']) for k,v in h.items())==e(4)-e(3)
print('PASS: all profiles, multivariate hypergeometric count oracle and exact expected-richness increment identity.')
