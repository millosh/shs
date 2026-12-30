import json
from pathlib import Path
from fractions import Fraction as F
r=json.loads(Path(__file__.replace('TEST.py','RESULTS.json')).read_text());classes={}
for c in r['classes']:
 for k in c['k']:
  a=(200*k+((20*k+1)//2))//(20*k+1)
  b=(200*k+((10*k+1)//2))//(10*k+1)
  assert [a,b]==c['quantized_hundredths']
  assert str(F(2*k,k+1)) in c['unit_input_values']
  classes[k]=(a,b)
assert set(classes)==set(range(1,9)) and len(set(classes.values()))==len(r['classes'])
print('PASS: integer half-up quotient oracle; classes and values verified.')
