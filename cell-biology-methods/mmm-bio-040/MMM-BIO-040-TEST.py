import sys,subprocess,json,math
from collections import Counter
from fractions import Fraction
from itertools import product
r=json.loads(subprocess.check_output([sys.executable,'MMM-BIO-040-CODE.py']))
x=r['x'];y=r['unlinked_y']
# Independent subset dynamic programming, no permutation enumeration.
d={(0,0):1}
for a in x:
    nxt=Counter()
    for (mask,k),count in d.items():
        for j,b in enumerate(y):
            if not mask>>j&1:nxt[mask|1<<j,k+(b>a)]+=count
    d=nxt
assert sum(d.values())==math.factorial(9)
for line in r['histogram']:
    k=line['positive'];w=line['witness_y'];assert sorted(w)==y and sum(b>a for a,b in zip(x,w))==k
    p=Fraction(sum(abs(2*sum(s)-9)>=abs(2*k-9) for s in product((0,1),repeat=9)),512)
    assert Fraction(line['exact_two_sided_p'])==p and line['permutations']==d[(511,k)]
    assert Fraction(sum(b-a for a,b in zip(x,w)),9)==1
assert r['significant_negative']==sum(c for (_,k),c in d.items() if k<=1)
assert r['significant_positive']==sum(c for (_,k),c in d.items() if k>=8)
print('PASS: independent subset DP covering 362880 matchings, exact 512 fair-sign outcomes and witness checks.')
