import runpy,itertools,math
from fractions import Fraction as F
from collections import defaultdict
m=runpy.run_path('MMM-MAIN-099-CODE.py');r=m['run']();g=defaultdict(set);h=defaultdict(set);n=0
for a,b,c in itertools.product(range(2),range(3),range(5)):
 n+=math.comb(1,a)*math.comb(2,b)*math.comb(4,c)
 k=a+b+c;q=F(4*a+2*b+c,12);f=int(a==1)+int(b==2)+int(c==4)
 g[k].add(q);h[k,q].add(f)
assert n==r['vectors'] and len(g)==r['micro_classes'] and sum(len(v)>1 for v in g.values())==r['mixed_macro_classes']
assert str(max(max(v)-min(v) for v in g.values()))==r['max_macro_gap'] and len(h)==r['joint_classes'] and sum(len(v)>1 for v in h.values())==r['joint_mixed_all_pass_families']
print('PASS: count-vector binomial multiplicity and common-denominator score oracle.')
