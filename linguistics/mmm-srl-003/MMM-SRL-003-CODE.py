"""Anonymous partitions of three grammatical functions; not an attested paradigm."""
import json
from itertools import product
def canon(x):
 d={};return tuple(d.setdefault(v,len(d)) for v in x)
def solve():
 ps=sorted({canon(t) for t in product(range(3),repeat=3)})
 table={}
 for a in ps:
  for b in ps:
   k=f'{len(set(a))},{len(set(b))}'
   t=table.setdefault(k,{'pairs':0,'fully_distinguish':0})
   t['pairs']+=1;t['fully_distinguish']+=len(set(zip(a,b)))==3
 return {'partitions':len(ps),'ordered_pairs':len(ps)**2,'classes':table,'ambiguous_two_block_pair':[[0,0,1],[0,0,1]],'distinguishing_two_block_pair':[[0,0,1],[0,1,0]]}
if __name__=='__main__':print(json.dumps(solve(),indent=2))
