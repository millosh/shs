from itertools import product,combinations
from fractions import Fraction as F
from collections import Counter
import json
def sign(x):return (x>0)-(x<0)
def run():
 counts=[p for p in product(range(7),repeat=2) if sum(p)]
 cs=[F(1,2),F(1),F(2)];hist=Counter();w=None; n_same=0;n_equal_depth=0;rev_equal_depth=0
 for a,b in combinations(counts,2):
  signs=tuple(sign((F(a[0])+c)/(a[1]+c)-(F(b[0])+c)/(b[1]+c)) for c in cs)
  hist[signs]+=1
  reversed_=min(signs)==-1 and max(signs)==1
  if sum(a)==sum(b):n_equal_depth+=1;rev_equal_depth+=reversed_
  if a[0]*b[1]==a[1]*b[0]:n_same+=reversed_
  if reversed_ and w is None:w={'a':a,'b':b,'signs':signs,'ratios':[[str((F(x)+c)/(y+c)) for x,y in (a,b)] for c in cs]}
 return dict(count_pairs=len(counts),comparisons=sum(hist.values()),pseudocounts=list(map(str,cs)),sign_histogram=[{'signs':k,'count':v} for k,v in sorted(hist.items())],strict_reversals=sum(v for k,v in hist.items() if min(k)==-1 and max(k)==1),equal_depth_comparisons=n_equal_depth,equal_depth_reversals=rev_equal_depth,equal_raw_ratio_reversals=n_same,witness=w)
if __name__=='__main__':print(json.dumps(run(),indent=2))
