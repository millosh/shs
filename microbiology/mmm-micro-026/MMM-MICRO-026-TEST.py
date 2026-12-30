from fractions import Fraction as F
from collections import Counter
import json
d=json.load(open('MMM-MICRO-026-RESULTS.json'));h=Counter()
for a in range(5):
 for b in range(5):
  s=F(a*(4-b)+(4-a)*b,16);p=F((a+b)*(8-a-b),28)
  h['greater' if s>p else 'less' if s<p else 'equal']+=1
  if a+b==4:assert d['equal_total_A4_B4'][f'{a},{b}']=={'balanced':str(s),'pooled':str(p)}
assert dict(h)==d['balanced_vs_pooled']
print('PASS exact two-label hypergeometric and product oracle.')
