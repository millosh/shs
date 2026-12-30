from fractions import Fraction as F
from itertools import product
import json
r=json.load(open('MMM-SRL-020-RESULTS.json'));a=[5125,608,8158,1085,2837,5995,2];b=[2145,210,2272,829,882,2316,44];c=[1619,97,58,34,34,563,0];d=[1961,511,253,134,126,1153,2]
def norm(v):return [F(x,sum(v)) for x in v]
def tv(x,y):return max(abs(sum((u-v)*z for u,v,z in zip(x,y,mask))) for mask in product((0,1),repeat=7))
assert r['case_tagged_totals']==[[23810,2405],[8698,4140]]
n,p=tv(norm(a),norm(b)),tv(norm(c),norm(d))
for key,value in [('noun_tv',n),('pron_tv',p),('pooled_tv',tv(norm([u+v for u,v in zip(a,c)]),norm([u+v for u,v in zip(b,d)]))),('equal_POS_weight_tv',tv([(u+v)/2 for u,v in zip(norm(a),norm(c))],[(u+v)/2 for u,v in zip(norm(b),norm(d))])),('mean_conditional_tv',(n+p)/2)]:
 assert F(r[key]['exact'])==value and r[key]['decimal']==float(value)
print('PASS maximum signed difference across all 128 case subsets')
