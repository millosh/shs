from itertools import product,permutations
from collections import Counter
def solve():
 h=Counter(); n=0
 for a,b,c in product(range(1,2),range(1,4),range(1,8)):
  used=a|b|c; tips={i for i in range(4) if not used>>i&1}
  for ranking in permutations(range(4)):
   h[f"{len(tips)}:{ranking[-1] in tips}"]+=1;n+=1
 return {"fixtures":n,"tip_count_and_latest_is_tip":dict(sorted(h.items()))}

if __name__=="__main__":
 import json
 print(json.dumps(solve(),sort_keys=True,indent=2))
