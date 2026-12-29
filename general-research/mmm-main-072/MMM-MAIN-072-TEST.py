import importlib.util,pathlib,itertools
from fractions import Fraction as F
p=pathlib.Path(__file__).parent;s=importlib.util.spec_from_file_location('study',p/'MMM-MAIN-072-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);r=m.run()
# Integer repeated-pair design oracle: each unordered pair has w_i*w_j tickets.
tickets=[(i,j) for i,j in itertools.combinations(range(4),2) for _ in range(r['weights'][i]*r['weights'][j])]
N=len(tickets); frequencies=[sum(i in s for s in tickets) for i in range(4)]
assert sum(frequencies)==2*N and [str(F(v,N)) for v in frequencies]==r['inclusion']
for row in r['rows']:
 y=row['y'];t=sum(y);vals=[(2*(y[i]+y[j]),N*(F(y[i],frequencies[i])+F(y[j],frequencies[j])),4*F(y[i]*frequencies[j]+y[j]*frequencies[i],frequencies[i]+frequencies[j])) for i,j in tickets]
 for k in range(3):
  assert sum(F(v[k]-t) for v in vals)/N==F(row['bias'][k])
  assert sum(F((v[k]-t)**2) for v in vals)/N==F(row['mse'][k])
assert r['ht_biased']==0 and r['ratio_biased']>0 and len(r['rows'])==256
print('PASS: integer ticket design; all exact biases and MSE; unbiased HT and conditional ratio witness')
