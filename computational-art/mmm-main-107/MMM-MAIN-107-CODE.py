from itertools import combinations
from collections import defaultdict,Counter
import json
def family(na,nb):
 g=defaultdict(Counter);n=0
 for a in combinations(range(8),na):
  for b in combinations(sorted(set(range(8))-set(a)),nb):
   seq=[0 if i in a else 1 if i in b else 2 for i in range(8)]
   counts=Counter(zip(seq,seq[1:]));key=(seq[0],seq[-1],tuple(counts[i,j] for i in range(3) for j in range(3)))
   longest=0;cur=0
   for v in seq:
    cur=cur+1 if v==0 else 0;longest=max(longest,cur)
   g[key][longest]+=1;n+=1
 return {'sequences':n,'transition_classes':len(g),'ambiguous_longest_A_run_classes':sum(len(v)>1 for v in g.values()),'ambiguous_sequence_count':sum(sum(v.values()) for v in g.values() if len(v)>1),'max_range':max(max(v)-min(v) for v in g.values())}
if __name__=='__main__':print(json.dumps({'3,3,2':family(3,3),'4,3,1':family(4,3)},indent=2,sort_keys=True))
