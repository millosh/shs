from runpy import run_path
from pathlib import Path
from fractions import Fraction
from collections import Counter
m=run_path(str(Path(__file__).with_name('MMM-SRF-022-CODE.py')))
labels=[i for i,c in enumerate(m['counts']) for _ in range(c)]
all4=Counter();total=Counter();num=Counter()
for s in range(4096):
 n=s.bit_count();k=len({labels[i] for i in range(12) if s>>i&1})
 total[n]+=1;all4[n]+=k==4;num[n]+=k
for z in m['run']():
 n=z['n'];assert z['all_four']==str(Fraction(all4[n],total[n])) and z['expected_labels']==str(Fraction(num[n],total[n]))
assert sum(total.values())==4096
print('PASS 4096 enumerated subsets versus inclusion-exclusion and expectation')
