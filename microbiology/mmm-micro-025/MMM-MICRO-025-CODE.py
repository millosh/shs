"""Anonymous classification sets only; no sequences, taxa or biological data."""
from itertools import combinations,product
from collections import Counter
import json
def run():
 pairs=list(combinations(range(4),2));h=Counter();w={};n=0
 for sets in product(pairs,repeat=4):
    if len(set().union(*map(set,sets)))!=4:continue
    vals={len(set(a)) for a in product(*sets)}
    assert vals==set(range(min(vals),max(vals)+1))
    k=f'{min(vals)}-{max(vals)}';h[k]+=1;n+=1;w.setdefault(k,sets)
 return {'all_fixtures':6**4,'full_union_fixtures':n,'feasible_richness_interval_histogram':dict(sorted(h.items())),'witnesses':w}
if __name__=='__main__':print(json.dumps(run(),indent=2))
