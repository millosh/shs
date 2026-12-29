"""Four-cell 4x4 decorative marker orientation under a single known-type cell loss."""
from itertools import combinations
from collections import Counter
import json
def rotate(s):return frozenset((c%4)*4+3-c//4 for c in s)
def rotations(s):
 r=[s]
 for _ in range(3):r.append(rotate(r[-1]))
 return r
def solve():
 hist=Counter();w={}
 for cells in combinations(range(16),4):
  r=rotations(frozenset(cells));m=min(len(r[0]^t) for t in r[1:]);hist[m]+=1
  w.setdefault(str(m),{'cells':cells,'rotations':[sorted(t) for t in r]})
 return {'masks':sum(hist.values()),'minimum_self_rotation_hamming_histogram':dict(sorted(hist.items())),'unique_orientation_nominal':sum(v for d,v in hist.items() if d>0),'unique_orientation_up_to_one_erasure':sum(v for d,v in hist.items() if d>=4),'witnesses':w}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))
