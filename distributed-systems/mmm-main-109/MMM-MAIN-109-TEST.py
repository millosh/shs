import json
from pathlib import Path
from collections import Counter
r=json.loads(Path(__file__.replace('TEST.py','RESULTS.json')).read_text());h=Counter()
for a in range(4):
 for b in range(4):
  left=max(a,b);right=min(a+3,b+3)
  for t in range(1,5):
   for l in (False,True):
    n=left<=t<right;c=left+1<=t<right-1
    h[','.join(map(str,(n,c,l)))]+=1
assert h==r['histogram'] and r['fixtures']==128
assert r['nominal_not_certified']==sum(v for k,v in h.items() if k.startswith('True,False,'))
print('PASS: interval-intersection/erosion oracle; no actual authority or action.')
