from itertools import combinations
from fractions import Fraction as F
from collections import Counter
import json
def run():
 h=Counter();excluded=0
 for a in combinations(range(8),4):
  for e in a:
   n=sum(i<4 for i in a)
   if n in (0,4):excluded+=1;continue
   risk=F(1,n if e<4 else 4-n);h[str(risk)]+=1
 return dict(total=280,excluded_empty_group=excluded,eligible=sum(h.values()),pooled_coverage='1/2',pooled_risk='1/4',worst_group_risk=dict(sorted(h.items())))
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
