from itertools import product
from fractions import Fraction as F
from collections import Counter
import json
def run():
 h=Counter();pairs=[]
 for p,q in product([F(i,4) for i in range(1,5)],repeat=2):
  a,b=4/p,6/q;h['reverse' if a>b else 'tie' if a==b else 'same']+=1
  pairs.append(a/b)
 return {'expected_recoveries':[4,6],'scenario_count':len(pairs),'direction_counts':dict(h),'latent_ratio_bounds':[str(min(pairs)),str(max(pairs))]}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
