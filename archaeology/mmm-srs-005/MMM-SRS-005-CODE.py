from itertools import combinations_with_replacement,product
from collections import defaultdict
import json
def run():
 groups=defaultdict(dict)
 for n in range(1,5):
  for q in combinations_with_replacement((1,2,3),n):groups[sum(q)].setdefault(n,q)
 g={}
 for a,b in product(sorted(groups),repeat=2):
  ranks={(i>j)-(i<j) for i,j in product(groups[a],groups[b])};g[a,b]=ranks
 k=(6,4)
 return {'shard_count_pairs':len(g),'ambiguous_rank_pairs':sum(len(v)>1 for v in g.values()),'opposite_rank_pairs':sum(-1 in v and 1 in v for v in g.values()),'example_fragment_counts':k,'example_possible_ranks':sorted(g[k]),'example_more_A':[groups[6][4],groups[4][2]],'example_fewer_A':[groups[6][2],groups[4][4]]}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
