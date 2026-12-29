"""Synthetic age-period-cohort linear attribution with no biological samples."""
from itertools import product
from collections import defaultdict
import json
grid=list(product(range(4),repeat=2))
allg=defaultdict(list);smallg=defaultdict(list)
for a,p,c in product(range(-3,4),repeat=3):
 # columns: age A, period A+C, cohort C
 y=tuple(a*A+p*(A+C)+c*C for A,C in grid)
 allg[y].append((a,p,c))
 if abs(p)<=1:smallg[y].append((a,p,c))
def count(g):
 return {'parameter_triples':sum(map(len,g.values())),'prediction_groups':len(g),'age_ambiguous':sum(len({v[0] for v in z})>1 for z in g.values()),'opposite_age_signs':sum(min(v[0] for v in z)<0<max(v[0] for v in z) for z in g.values())}
example=tuple(A+C for A,C in grid)
print(json.dumps({'unrestricted_integer_grid':count(allg),'restricted_period_grid':count(smallg),'witness':{'prediction':'A+C','unrestricted':allg[example],'restricted':smallg[example],'combined_slopes':[1,1]}},indent=2))
