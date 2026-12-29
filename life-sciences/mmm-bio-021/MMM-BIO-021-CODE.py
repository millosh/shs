"""Anonymous two-group rank concordance with censored low measurements."""
from itertools import combinations_with_replacement,product
from fractions import Fraction as F
from collections import Counter
import json
def completions(x):return product(*[(0,1) if q==-1 else (q,) for q in x])
def score(a,b):return F(sum(2*(x>y)+(x==y) for x in a for y in b),2*len(a)*len(b))
def solve():
 obs=list(combinations_with_replacement((-1,2,3),3));rows=[]
 for a,b in product(obs,repeat=2):
  v={score(x,y) for x in completions(a) for y in completions(b)}
  lo,hi=min(v),max(v);mid=score(a,b)
  rows.append({'a':a,'b':b,'low':str(lo),'high':str(hi),'tie_score':str(mid),'strict_straddle':lo<F(1,2)<hi,'nonidentification':lo!=hi})
 return {'pairs':len(rows),'ambiguous':sum(r['nonidentification'] for r in rows),'strict_straddle':sum(r['strict_straddle'] for r in rows),'rows':rows}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))
