"""Anonymous documents and same-claim lineage equivalence; not ethnographic counts."""
from collections import Counter
import json
def partitions(xs):
 if not xs:yield ();return
 for p in partitions(xs[1:]):
  yield ((xs[0],),)+p
  for j in range(len(p)):yield p[:j]+((xs[0],)+p[j],)+p[j+1:]
def compute():
 h=Counter();pairs=Counter()
 for a in partitions(tuple(range(4))):
  for b in partitions(tuple(range(4,6))):
   x,y=len(a),len(b);pairs[x,y]+=1
   h['A' if x>y else 'B' if x<y else 'tie']+=1
 return {'document_counts':[4,2],'lineage_partitions':sum(h.values()),'root_vote':dict(h),'root_pair_counts':{f'{x},{y}':n for (x,y),n in sorted(pairs.items())},'assumption':'same claim within lineage; partitions unweighted for enumeration only'}
if __name__=='__main__':print(json.dumps(compute(),indent=2,sort_keys=True))
