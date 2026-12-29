"""Exact abstract transformation extents: no real chemical species or processing."""
from itertools import product
from collections import defaultdict
import json
def calculate():
    groups=defaultdict(list)
    for x,y,z in product(range(5),repeat=3):
        groups[(x+z,y+z)].append((x,y,z))
    rows=[]
    for (a,c),vs in sorted(groups.items()):
        gross=[sum(v) for v in vs]
        rows.append(dict(net=[-a,a-c,c],solutions=len(vs),gross_min=min(gross),gross_max=max(gross)))
    return dict(extent_profiles=125,net_vectors=len(rows),ambiguous_net_vectors=sum(r['solutions']>1 for r in rows),gross_ambiguous=sum(r['gross_min']!=r['gross_max'] for r in rows),max_solutions=max(r['solutions'] for r in rows),rows=rows)
if __name__=='__main__':print(json.dumps(calculate(),indent=2,sort_keys=True))
