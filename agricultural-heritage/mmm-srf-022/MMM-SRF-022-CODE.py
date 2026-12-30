from math import comb
from fractions import Fraction as F
from itertools import combinations
import json
counts=[7,2,2,1]
def C(n,k):return comb(n,k) if 0<=k<=n else 0
def run():
 out=[]
 for n in range(13):
  den=C(12,n)
  all4=sum((-1)**len(j)*C(12-sum(counts[i] for i in j),n) for k in range(5) for j in combinations(range(4),k))
  expected=sum((F(1)-F(C(12-c,n),den) for c in counts),F(0))
  out.append({'n':n,'all_four':str(F(all4,den)),'expected_labels':str(expected)})
 return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
