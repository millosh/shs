"""Abstract dimensionless stable first-order response; no physiological variables."""
from itertools import combinations
from fractions import Fraction as F
from collections import Counter
import json
def solve():
 rows=[];peak=Counter();end=Counter();pairs={}
 for plus in combinations(range(6),3):
  u=tuple(1 if i in plus else -1 for i in range(6));x=F(0);trace=[]
  for z in u:x=x/2+z;trace.append(x)
  p=max(map(abs,trace));e=abs(x);peak[str(p)]+=1;end[str(e)]+=1
  rows.append({'input':u,'state':list(map(str,trace)),'peak':str(p),'endpoint_abs':str(e)})
 return {'traces':rows,'n':len(rows),'peak_histogram':dict(peak),'endpoint_histogram':dict(end),'peak_range':list(map(str,[min(map(F,peak)),max(map(F,peak))])),'endpoint_range':list(map(str,[min(map(F,end)),max(map(F,end))]))}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))
