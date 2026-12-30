from runpy import run_path
from pathlib import Path
from fractions import Fraction as F
from itertools import product
m=run_path(str(Path(__file__).with_name('MMM-SRS-021-CODE.py')));r=m['run']()
for pair,x in r['tie_relative_detection'].items():
    a,b=pair.split('/');n,A=m['rows'][a];k,B=m['rows'][b]
    A,B=F(A),F(B);t=F(x['tie_detection_ratio'])
    # choose p_high=1, p_low=1/t, then density estimates equal
    assert F(n)/A==F(k)/(B/t)
    assert F(n)/A < F(k)/(B/(t+F(1,100)))
    assert F(n)/A > F(k)/(B/(t-F(1,100)))
    vals=[F(n,k)*(B+j*F('0.05'))/(A+i*F('0.05')) for i,j in product((-1,1),repeat=2)]
    assert list(map(float,(min(vals),max(vals))))==x['area_round_interval']
print('PASS exact tie, both sides and all four rounding-corner checks')
