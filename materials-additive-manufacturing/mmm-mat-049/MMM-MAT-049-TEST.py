import runpy,itertools
from collections import Counter
m=runpy.run_path('MMM-MAT-049-CODE.py');r=m['run']();h=Counter()
for s in itertools.product(m['A'],repeat=4):
 # Choose one directed relative offset per edge. Closure is the zero residue coefficient.
 p=[1,0,0,0]
 for choices in s:p=[sum(p[(k-d)%4] for d in choices) for k in range(4)]
 assert sum(p)==16
 h[p[0]]+=1
assert h==r['anchored_assignment_histogram'] and sum(h.values())==r['patterns']
print('PASS: independent cyclic-convolution oracle over 1296 pair-compatible patterns.')
