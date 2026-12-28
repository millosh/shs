"""Synthetic logical scenario probes; no actual institution or authority."""
from itertools import combinations
from collections import Counter
import json
PROBES=[1,2,4,8,16,21,6,24,31] # five singletons, three overlapping masks, one all-class
STATES=[0]+[1<<i for i in range(5)]+[(1<<i)|(1<<j) for i,j in combinations(range(5),2)]
def signatures(idx,states):
    return [tuple(bool(s&PROBES[i]) for i in idx) for s in states]
def run():
    rows=[]
    for k in range(10):
        det=single=pair=0;max_unique=0;witness=None
        for idx in combinations(range(9),k):
            sig=signatures(idx,STATES);u=len(set(sig));max_unique=max(max_unique,u)
            d=all(s!=sig[0] for s in sig[1:])
            single+=len(set(sig[:6]))==6
            pair+=u==16
            det+=d
            if d and u<16 and witness is None:witness={"indices":idx,"distinct":u}
        rows.append({"probes":k,"subsets":len(list(combinations(range(9),k))),"detect_all_nonzero":det,"identify_zero_and_single":single,"identify_zero_single_pairs":pair,"max_distinct_signatures":max_unique,"detection_not_identification_witness":witness})
    return {"state_count":16,"probe_masks":PROBES,"rows":rows,"minimum_detect":next(r["probes"] for r in rows if r["detect_all_nonzero"]),"minimum_single":next(r["probes"] for r in rows if r["identify_zero_and_single"]),"minimum_pairs":next(r["probes"] for r in rows if r["identify_zero_single_pairs"])}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
