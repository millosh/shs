from collections import Counter
from math import factorial
from itertools import combinations_with_replacement
import importlib.util
from pathlib import Path
s=importlib.util.spec_from_file_location('q',Path(__file__).with_name('MMM-MAIN-143-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
# Count occupancy partitions and their multiplicities instead of assigning members' choices.
h=Counter()
for o in combinations_with_replacement(range(3),3):
    n=Counter(o);mult=factorial(3)
    for v in n.values():mult//=factorial(v)
    h[(3-len(n),3-sum(v>=2 for v in n.values()),3-sum(v==3 for v in n.values()))]+=mult
assert h==m.counts()=={(0,3,3):6,(1,2,3):18,(2,2,2):3}
assert sum(h.values())==27
print('PASS: occupancy multiplicity oracle, all 27 assignments; exact declaration/implementation distinction.')
