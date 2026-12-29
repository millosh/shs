"""Exact unlabeled family-richness partitions of 69 plants into 36 families."""
import json
from fractions import Fraction
def partitions(n, cap=None):
    if not n:
        yield ()
        return
    for k in range(min(n,cap if cap is not None else n),1-1,-1):
        for rem in partitions(n-k,k):
            yield (k,)+rem
def results():
    n,f=69,36
    low={};high={};mins={};maxs={};count=0
    for extra in partitions(n-f):
        if len(extra)>f:continue
        a=[x+1 for x in extra]+[1]*(f-len(extra))
        assert len(a)==f and sum(a)==n
        measures={"largest_family":max(a),"singleton_families":a.count(1),"top3_taxa":sum(a[:3]),"sum_squared_family_sizes":sum(x*x for x in a)}
        for k,v in measures.items():
            if k not in low or v<low[k]:low[k]=v;mins[k]=a
            if k not in high or v>high[k]:high[k]=v;maxs[k]=a
        count+=1
    return {"source_aggregates":{"reported_medicinal_plants":n,"reported_families":f,"informants":220},
            "enumerated_unlabeled_family_size_profiles":count,"minimum":low,"maximum":high,
            "minimum_witnesses":mins,"maximum_witnesses":maxs,
            "family_HHI_bounds":[str(Fraction(low["sum_squared_family_sizes"],n*n)),str(Fraction(high["sum_squared_family_sizes"],n*n))],
            "scope":"mathematical bounds on hypothetical family richness profiles; not observed family counts or efficacy"}
if __name__=="__main__": print(json.dumps(results(),sort_keys=True,indent=2))
