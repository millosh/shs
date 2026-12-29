"""Artificial directed recognition graph, not actual rules or agreements."""
from itertools import product
import json
N=4; E=tuple((i,j) for i in range(N) for j in range(N) if i!=j)
def closure(es):
    reach=set(es)|{(i,i) for i in range(N)}
    for k in range(N):
        reach|={(i,j) for i in range(N) for j in range(N) if (i,k) in reach and (k,j) in reach}
    return reach-{(i,i) for i in range(N)}
def run():
    nontrans=0;total=0;maximum=0;hist={}
    for flags in product((0,1),repeat=len(E)):
        es={e for e,f in zip(E,flags) if f}; extra=len(closure(es)-es)
        nontrans+=bool(extra);total+=extra;maximum=max(maximum,extra);hist[extra]=hist.get(extra,0)+1
    return {'graphs':2**len(E),'graphs_with_unsupported_inference':nontrans,'extra_edges_total':total,'max_extra_edges':maximum,'extra_edge_histogram':hist,'witness_direct':[[0,1],[1,2]],'witness_unsupported':[[0,2]]}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
