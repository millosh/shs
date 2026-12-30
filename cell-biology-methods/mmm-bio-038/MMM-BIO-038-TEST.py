import importlib.util
from itertools import combinations
from fractions import Fraction as F
from collections import Counter
from pathlib import Path
s=importlib.util.spec_from_file_location('q',Path(__file__).with_name('MMM-BIO-038-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
# Distinct pixel subset enumeration (not allocation loops); deduplicate count vectors.
labels=tuple(i for i,s in enumerate(m.S) for _ in range(s))
a=set()
for ids in combinations(range(len(labels)),m.REC):
    c=Counter(labels[i] for i in ids);a.add(tuple(c[i] for i in range(len(m.S))))
h=Counter(sum(2*v>=s for v,s in zip(x,m.S)) for x in a)
scores={x:sum(F(v,s) for v,s in zip(x,m.S))/len(m.S) for x in a}
g=m.calc()
assert len(a)==g['feasible_count_allocations'] and h==g['objects_at_least_half_covered_histogram']
assert min(scores.values())==F(g['macro_recall_min']) and max(scores.values())==F(g['macro_recall_max'])
assert scores[tuple(g['macro_min_witness'])]==min(scores.values()) and scores[tuple(g['macro_max_witness'])]==max(scores.values())
print('PASS: all 18 choose 9 pixel subsets deduplicated; exact allocation count, threshold histogram, macro extrema and witnesses.')
