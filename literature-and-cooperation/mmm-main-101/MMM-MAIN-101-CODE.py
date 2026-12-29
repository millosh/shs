"""Synthetic cooperative proposal availability; no actual organization or legal policy."""
from itertools import combinations
import json
def solve():
    V=range(5); E=list(combinations(V,2)); hist={}; examples={}
    for proposals in combinations(E,4):
        minimum=next(k for k in range(6) if any(all(set(w)&set(e) for e in proposals) for w in combinations(V,k)))
        hist[minimum]=hist.get(minimum,0)+1
        examples.setdefault(minimum,proposals)
    return {'actors':5,'proposals_each':4,'fixtures':sum(hist.values()),'minimum_withdrawals_histogram':hist,'witnesses':examples}
if __name__=='__main__':print(json.dumps(solve(),indent=2))
