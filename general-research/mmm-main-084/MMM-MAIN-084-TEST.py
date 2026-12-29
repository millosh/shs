"""Independent circle-contact residual and inverse identifiability."""
from fractions import Fraction as F
from collections import defaultdict
import json
from pathlib import Path
x=json.loads(Path('MMM-MAIN-084-RESULTS.json').read_text())
groups=defaultdict(set)
for r in x['rows']:
 k,b,v,d,t,q=map(F,[r['radius_ratio'],r['impact_squared'],r['speed_squared'],r['depth'],r['total_duration_squared'],r['flat_duration_ratio_squared']])
 assert 0<q<1 and d==k*k and 0<=b<(1-k)**2 and v>0
 # first and second contacts satisfy squared center separation; solve their difference independently
 assert b+v*t/4==(1+k)**2 and b+v*t*q/4==(1-k)**2
 assert v==16*k/(t*(1-q)) and b==(1+k)**2-v*t/4
 groups[d,t].add(q)
assert len(groups)==x['groups']==3 and all(len(v)==5 for v in groups.values()) and x['cases']==len(x['rows'])==15
print('PASS: contact residuals, inverse and all 15 distinct within-group ratios')
