"""Independent counting via cumulative maxima and polynomial convolution."""
import json
from collections import Counter
from pathlib import Path
h=Counter({(0,0):1})
for baseline in range(3):
 c=Counter()
 # maximum of 2 independent alternative values has CDF count (x+1)^2
 for m in range(3):
  regret=max(m-baseline,0)
  c[int(regret>0),regret]+=(m+1)**2-m*m
 nxt=Counter()
 for (k,r),a in h.items():
  for (j,s),b in c.items(): nxt[k+j,r+s]+=a*b
 h=nxt
x=json.loads(Path('MMM-MAIN-081-RESULTS.json').read_text())
assert x['tables']==3**6==sum(h.values())
assert h==Counter({(r['strictly_better_contexts'],r['total_regret']):r['count'] for r in x['joint_histogram']})
assert x['locally_maximal_everywhere']==36==h[0,0] and x['max_regret']==3
print('PASS: independent cumulative-maximum counts and polynomial convolution; full histogram and limits')
