"""Independent fiber occupancy count: squared and cubed map counts."""
import json
from math import comb,factorial
from collections import Counter
from pathlib import Path
x=json.loads(Path('MMM-MAIN-085-RESULTS.json').read_text())
# constant two labels: 3-state maps with image sizes 1,2,3: 3,18,6.
# nonconstant six labels: singleton fixed; size-two fiber has 2 constant and 2 bijective maps.
h={(1,1):2*3,(1,2):2*comb(3,2)*(2**3-2),(1,3):2*factorial(3),(2,2):6*2,(2,3):6*2}
assert h=={(r['observed_labels'],r['retained_states']):r['count'] for r in x['histogram']}
assert sum(h.values())==x['compatible']==78
for name,w in x['nonconstant_witness'].items():
 o,f=w['observation'],w['transformation'];assert [o[j] for j in f]==o
 assert (len(set(f))==3)==(name=='reversible')
print('PASS: independent fiber counts and reversible/irreversible witnesses')
