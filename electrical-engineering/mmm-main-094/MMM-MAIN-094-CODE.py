"""Exact binary aperture fixture, not an ADC performance measurement."""
from itertools import product
from collections import defaultdict
import json

def solve():
    groups=[defaultdict(list),defaultdict(list)]
    for b in product(range(2),repeat=8):
        y=tuple(b[i]+b[(i+1)%8] for i in range(8))
        for g,key in zip(groups,(y[::2],y)):
            g[key].append(b)
    return {name:dict(classes=len(g),ambiguous=sum(len(v)>1 for v in g.values()),max_preimage=max(map(len,g.values())),max_transition_gap=max(max(sum(b[i]!=b[(i+1)%8] for i in range(8)) for b in v)-min(sum(b[i]!=b[(i+1)%8] for i in range(8)) for b in v) for v in g.values()),witness=next((list(map(list,v)) for v in g.values() if len(v)>1),None)) for name,g in zip(('disjoint','overlap'),groups)}
if __name__=='__main__':print(json.dumps(solve(),indent=2))
