import importlib.util
from pathlib import Path
from fractions import Fraction as F
from math import lcm
s=importlib.util.spec_from_file_location('q',Path(__file__).with_name('MMM-SRS-027-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
g=m.calc()
assert g['pooled_counts']==(534725,57877,825428,76238)
weights=lcm(*(sum(v) for v in m.REG.values()))
num=den=0
for r,(a,b,c,d) in m.REG.items():
    # Compare conditional proportions by exact cross-products, not differences or odds.
    q=d*(a+b)-b*(c+d)
    assert (q>0)-(q<0)==(F(g['regional'][r]['odds_ratio'])>1)-(F(g['regional'][r]['odds_ratio'])<1)
    assert F(g['regional'][r]['difference'])*(a+b)*(c+d)==q
    w=weights//(a+b+c+d);num+=w*a*d;den+=w*b*c
assert F(g['mantel_haenszel_OR'])==F(num,den)
assert min(F(v['odds_ratio']) for v in g['regional'].values())<=F(num,den)<=max(F(v['odds_ratio']) for v in g['regional'].values())
print('PASS: all regional counts sum to official national row; exact cross-products and independent common-denominator MH oracle.')
