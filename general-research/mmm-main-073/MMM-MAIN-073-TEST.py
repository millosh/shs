import importlib.util,pathlib,itertools
from fractions import Fraction as F
p=pathlib.Path(__file__).parent;s=importlib.util.spec_from_file_location('study',p/'MMM-MAIN-073-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);r=m.run()
# Explicit realizable 2x2 contingency tables on ten equally weighted conditional states.
for row in r['rows']:
 a,b=row['marginals_tenths'];vals=[]
 for n11 in range(11):
  counts=(n11,a-n11,b-n11,10-a-b+n11)
  if min(counts)>=0:vals.append(F(4,5)*F(10-counts[3],10))
 assert min(vals)==F(row['low']) and max(vals)==F(row['high'])
 assert F(row['low'])<=F(row['independent'])<=F(row['high'])
 c=F(r['comparator']);relation='always_above' if all(v>c for v in vals) else 'always_below' if all(v<c for v in vals) else 'strictly_both' if min(vals)<c<max(vals) else 'touches'
 assert relation==row['relation']
assert len(r['rows'])==81 and r['classes']['strictly_both']>0
print('PASS: exhaustive feasible contingency tables; independent-value bounds; rank ambiguity witness')
