from runpy import run_path
from pathlib import Path
from fractions import Fraction as F
m=run_path(str(Path(__file__).with_name('MMM-SRS-022-CODE.py')))
a,b=m['data'].values()
def p(x,y):return sum(F(t-m,t)*s for (t,m),(s,_) in zip(x,y))/sum(s for s,_ in y)
aa,bb,ab,ba=p(a,a),p(b,b),p(a,b),p(b,a)
z=m['run']()
assert F(z['Belgrade_share']['exact'])==aa and F(z['Vojvodina_share']['exact'])==bb
assert F(z['within']['exact'])==((aa-ba)+(ab-bb))/2
assert F(z['mix']['exact'])==((aa-ab)+(ba-bb))/2
assert F(z['difference']['exact'])==aa-bb
print('PASS exact two-order counterfactual average against symmetric decomposition')
