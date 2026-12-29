import runpy,itertools
from collections import defaultdict
from fractions import Fraction
m=runpy.run_path('MMM-SRL-004-CODE.py');R=m['run']();g=defaultdict(list)
for a,b in itertools.product(range(1,25),repeat=2):
 q,r=divmod(10*a,b);k=q+(2*r>b or (2*r==b and q%2==1));g[k].append((a,b))
v=g[10]
assert len(g)==R['rounded_bins'] and len(v)==R['one_bin_pairs'];assert [sum(a<b for a,b in v),sum(a==b for a,b in v),sum(a>b for a,b in v)]==R['one_bin_less_equal_greater']
assert sum(len({(a>b)-(a<b) for a,b in w})>1 for w in g.values())==R['mixed_direction_bins']
assert str(min(Fraction(a,b) for a,b in v))==R['one_bin_min'] and str(max(Fraction(a,b) for a,b in v))==R['one_bin_max']
print('PASS: integer quotient/remainder ties-to-even oracle across all 576 hypothetical pairs.')
