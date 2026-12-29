import runpy
from fractions import Fraction as F
m=runpy.run_path('MMM-SRS-003-CODE.py');r=m['solve']();assert (r['total2011'],r['total2022'])==(7186862,6647003)
assert r['net']==-539859 and r['gains']==21965 and r['losses']==561824
a,b=r['total2011'],r['total2022']
# Cross-product surplus formula, no floating rounding.
num=sum(max(0,y*a-x*b) for x,y in m['DATA'].values())
assert F(num,a*b)==F(r['share_total_variation'])
assert sum(F(v['share_change']) for v in r['regions'].values())==0
print('PASS national totals, signed regional decomposition, and cross-product normalized share identity')
