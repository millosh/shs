from fractions import Fraction as F
import itertools,json,subprocess,sys
d=json.loads(subprocess.check_output([sys.executable,'MMM-BIO-041-CODE.py']))
allcounts={tuple(sorted(x)) for x in itertools.product(range(1,10),repeat=4) if sum(x)==12};assert allcounts=={tuple(x['counts']) for x in d}
for x in d:
 m=x['counts'];units=[u for u,n in enumerate(m) for _ in range(n)]
 def v(w):return sum(w[i]*w[j]*(1 if i==j else F(1,2) if a==b else 0) for i,a in enumerate(units) for j,b in enumerate(units))
 assert v([F(1,12)]*12)==F(x['pooled_variance'])
 assert v([F(1,4*m[i]) for i in units])==F(x['equal_unit_variance'])
print('PASS independent labeled assignment and full covariance matrix')
