import importlib.util,pathlib,itertools
from fractions import Fraction as F
p=pathlib.Path(__file__).parent;s=importlib.util.spec_from_file_location('study',p/'MMM-BIO-020-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);r=m.run()
# Reverse cumulative minimum of rank-adjusted p values is the independent reference.
def oracle(p):
 n=len(p)
 return sum(min(F(n)*p[j]/(j+1) for j in range(i,n))<=F(1,20) for i in range(n))
for row in r['rows']:
 p=list(map(F,row['p']));assert oracle(p)==row['before'] and oracle(p+[F(1)])==row['after']<=row['before']
assert len(r['rows'])==715 and r['changed']>0
assert r['max_loss']==4
print('PASS: adjusted-p oracle; 715 multisets and monotonicity; maximal-loss witness')
