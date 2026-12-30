from math import factorial
from itertools import product
from collections import Counter
import json
from pathlib import Path
r=json.loads(Path(__file__.replace('TEST.py','RESULTS.json')).read_text());h=Counter()
for a in product(range(3),repeat=3):
 if sum(a)!=3:continue
 b=tuple(2-i for i in a);k=sum(i>0 and j>0 for i,j in zip(a,b))
 w=factorial(3)**2
 for i,j in zip(a,b):w//=factorial(i)*factorial(j)
 h[str(k)]+=w
assert r['assignments']==90 and r['shared_bin_histogram']==h
print('PASS: multinomial context allocation oracle, fixed pooled bin totals.')
