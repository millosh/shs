from fractions import Fraction as F
from itertools import product
import json
d=json.load(open('MMM-SRF-009-RESULTS.json'))
for k,(a,b) in d['year_pairs'].items():
 vals=[F(b-a)+y-x for x,y in product((0,1),repeat=2)]
 assert [min(vals),max(vals)]==d['conservative_year_lag_bounds'][k]
for q in d['comparisons']:
 a,b=q['a'],q['b'];x,y=d['conservative_year_lag_bounds'][a],d['conservative_year_lag_bounds'][b]
 assert all(i<j for i,j in product(x,y))==q['all_independent_year_endpoints_ordered']
print('PASS independent within-year endpoint sensitivity, not actual event dates.')
