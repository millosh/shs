"""Finite four-label order-balance audit; no human data."""
from itertools import permutations, product
from collections import Counter
import json
from pathlib import Path
def solve():
    p=list(permutations(range(4))); hist=Counter(); witnesses={}
    for rows in product(p,repeat=4):
        if any(len(set(c))!=4 for c in zip(*rows)):continue
        counts=Counter((a,b) for row in rows for a,b in zip(row,row[1:]))
        distinct=len(counts);hist[distinct]+=1
        witnesses.setdefault(str(distinct),{'rows':rows,'adjacency_counts':[[counts[a,b] for b in range(4)] for a in range(4)]})
    return {'ordered_latin_squares':sum(hist.values()),'distinct_directed_predecessors_histogram':dict(sorted(hist.items())),'fully_first_order_balanced':hist[12],'witnesses':witnesses}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))
