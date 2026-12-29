"""Synthetic count profiles; raw Bray-Curtis and absolute count gradient."""
from fractions import Fraction as F
from itertools import product,combinations
from collections import defaultdict,Counter
import json
def run():
 ps=[p for p in product(range(4),repeat=3) if sum(p)>0]
 groups=defaultdict(Counter); witness={}
 for x,y in combinations(ps,2):
  # condition on equal observed richness, not equal totals
  if sum(a>0 for a in x)!=sum(b>0 for b in y):continue
  A=sum(min(a,b) for a,b in zip(x,y));B=sum(x)-A;C=sum(y)-A
  den=2*A+B+C;bc=F(B+C,den);g=F(abs(B-C),den)
  k=(sum(a>0 for a in x),bc)
  groups[k][g]+=1;witness.setdefault((k,g),[x,y])
 ambiguous=[k for k in sorted(groups) if len(groups[k])>1]
 k=next(k for k in ambiguous if k==(3,F(1,3)))
 lo,hi=min(groups[k]),max(groups[k])
 return {'profiles':len(ps),'pairs':sum(sum(v.values()) for v in groups.values()),'classes':len(groups),'ambiguous':len(ambiguous),'rows':[{'richness':r,'bray_curtis':str(bc),'gradient_histogram':{str(x):n for x,n in sorted(c.items())}} for (r,bc),c in sorted(groups.items())],'witness':{'richness':k[0],'bc':str(k[1]),'min_gradient':str(lo),'max_gradient':str(hi),'low':witness[k,lo],'high':witness[k,hi]}}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
