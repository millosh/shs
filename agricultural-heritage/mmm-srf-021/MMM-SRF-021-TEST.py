from runpy import run_path
from pathlib import Path
from fractions import Fraction
m=run_path(str(Path(__file__).with_name('MMM-SRF-021-CODE.py')));r=m['run']()
a=[(7,1249),(36,688),(39,173),(352,1593),(767,1267)]
assert sum(x for x,y in a)==1201 and sum(y for x,y in a)==4970
assert r['pooled']==float(Fraction(1201,4970))
assert r['equal_group']==float(sum(Fraction(x,y) for x,y in a)/5)
names=list(m['rows']);rev=[]
for i,(x,y) in enumerate(a):
    for j,(z,w) in enumerate(a):
        if i<j and (x-z)*(x*w-z*y)<0:rev.append([names[i],names[j]])
assert rev==[list(x) for x in r['count_share_reversals']]
print('PASS independent denominators, exact cross-products and pooled/macro reconstruction')
