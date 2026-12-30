import json
from math import comb
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
r=json.loads(Path(__file__.replace('TEST.py','RESULTS.json')).read_text());h=Counter()
for n in (1,2,3):
 w=comb(4,n)*comb(4,4-n);h[str(F(1,n))]+=w*n;h[str(F(1,4-n))]+=w*(4-n)
assert r['worst_group_risk']==h and r['excluded_empty_group']==8 and sum(h.values())==272
print('PASS: binomial allocation and error position oracle; 272 eligible, 8 empty-group cases.')
