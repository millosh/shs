"""Independent multiplicity enumeration and moment identity."""
import json
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from pathlib import Path
x=json.loads(Path('MMM-BIO-023-RESULTS.json').read_text());g=defaultdict(set)
for c in product(range(5),repeat=5):
 if sum(c)!=4:continue
 r=tuple(i for i,n in enumerate(c,1) for _ in range(n))
 # hit mass for type i proportional to n_i i; conditional integral of 1-z^2 over [-1,1] is 2/3
 w=sum(n*i for i,n in enumerate(c,1))
 section=sum(F(n*i,w)*F(2*i*i,3) for i,n in enumerate(c,1))
 volume=sum(F(n*i**3,4) for i,n in enumerate(c,1))
 g[section].add((r,volume))
ref={F(row['normalized_mean_section_area']):{(tuple(p['radii']),F(p['normalized_mean_volume'])) for p in row['profiles']} for row in x['rows']}
assert g==ref and sum(map(len,g.values()))==x['profiles']==70 and len(g)==x['classes']==58
assert sum(len({v for r,v in a})>1 for a in g.values())==x['ambiguous']==7
print('PASS: independent multiplicity census and size-weighted integral, full 70-profile classes')
