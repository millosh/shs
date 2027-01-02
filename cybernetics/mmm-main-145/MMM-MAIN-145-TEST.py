import importlib.util
from itertools import product,combinations
from collections import Counter
from pathlib import Path
s=importlib.util.spec_from_file_location('q',Path(__file__).with_name('MMM-MAIN-145-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
sets=[tuple(S) for k in range(1,4) for S in combinations(range(3),k)]
h=Counter()
for a in product(sets,repeat=4):
    k=min(len(set(x)) for x in product(*a))
    # A pairwise-disjoint family has cardinality equal to number of chosen nonempty sets;
    # test by sum of sizes equal to union size.
    l=max(len(T) for n in range(1,5) for T in combinations(a,n) if sum(map(len,T))==len(set().union(*map(set,T))))
    h[k,l]+=1
assert h=={(x['minimum_repertoire'],x['disjoint_lower_bound']):x['count'] for x in m.calc()['histogram']}
assert all(k>=l for k,l in h) and sum(h.values())==2401
assert min(len(set(x)) for x in product((0,1),(1,2),(0,2),(0,1)))==2
print('PASS: all 2401 set families; explicit response assignments and union-size lower bound, triangular obstruction.')
