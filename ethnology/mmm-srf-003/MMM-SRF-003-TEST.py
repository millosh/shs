import runpy
from itertools import combinations
from fractions import Fraction as F
from math import comb
r=runpy.run_path('MMM-SRF-003-CODE.py')['solve']()
for x in r:
 n,k=x['n'],x['missing'];p=0;connected=0
 for missing in combinations(range(n),k):
  rem=set(range(n))-set(missing);count=0
  for a,b in combinations(sorted(rem),2):
   forward=all(i in rem for i in range(a,b+1))
   backward=x['topology']=='cycle' and all(i in rem for i in list(range(b,n))+list(range(a+1)))
   count+=forward or backward
  p+=count;connected+=count==comb(n-k,2)
 assert connected==x['connected_cases'] and F(p,comb(n,k)*comb(n-k,2))==F(x['mean_reachable_pair_fraction'])
print('PASS independent pairwise route-presence oracle across all 36 parameter combinations')
