"""Artificial chronologically ordered single-parent provenance histories."""
from itertools import product
import json
N=5; ROOT=-1; UNKNOWN=-2
def partials():return ((ROOT,)+x for x in product(*(range(UNKNOWN,i) for i in range(1,N))))
def count_bounds(p):
    lo=p.count(ROOT)
    return lo,lo+p.count(UNKNOWN)
def run():
    counts={"definitely_below_two":0,"definitely_at_least_two":0,"ambiguous":0}
    hist={};witness=None
    for p in partials():
        lo,hi=count_bounds(p)
        key=f"{lo}-{hi}";hist[key]=hist.get(key,0)+1
        k="definitely_below_two" if hi<2 else "definitely_at_least_two" if lo>=2 else "ambiguous"
        counts[k]+=1
        if k=="ambiguous" and witness is None:witness={"partial":p,"min_roots":lo,"max_roots":hi}
    return {"records_per_history":N,"partial_histories":sum(counts.values()),"counts":counts,"bounds_histogram":hist,"witness":witness}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
