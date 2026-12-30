from itertools import combinations,product
from collections import Counter
from fractions import Fraction as F
import json
def run():
 h=Counter();z={}
 for p,q in product(combinations(range(8),4),repeat=2):
  n=len(set(p)&set(q));h[n]+=1
  sizes=[2**(int(i in p)+int(i in q)) for i in range(8)]
  z[n]={'fully_identified':sizes.count(1),'mean_candidate_count':str(F(sum(sizes),8)),'uniform_guess_expected_accuracy':str(sum(F(1,x) for x in sizes)/8)}
 return {'assignments':sum(h.values()),'overlap_histogram':dict(sorted(h.items())),'metrics':dict(sorted(z.items()))}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
