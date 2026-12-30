import itertools,json,sys,subprocess
from collections import Counter
from fractions import Fraction
d=Counter()
for a in itertools.product(range(-2,3),repeat=5):
 if len(set(a))!=5:continue
 x=range(1,6);assert sum(a)==0 and sum(t*t for t in a)==10
 # slope = sum of pairwise cross-products / sum squared pairwise differences
 num=sum((j-i)*(a[j-1]-a[i-1]) for i in x for j in x if i<j)
 den=sum((j-i)**2 for i in x for j in x if i<j)
 d[int(Fraction(num,den)*10)]+=1
r=json.loads(subprocess.check_output([sys.executable,'MMM-BIO-032-CODE.py']))
assert {str(k):v for k,v in d.items()}==r['slope_numerator_distribution'] and sum(d.values())==120
assert min(d)==-10 and max(d)==10
print('PASS: Cartesian fixtures and pair-difference slope; same bias and squared error, 120 arrangements.')
