from itertools import combinations_with_replacement,permutations
from fractions import Fraction as F
import json
def mse(a,b):return F(sum((x-y)**2 for x,y in zip(a,b)),len(a))
def run():
    ms=list(combinations_with_replacement(range(4),4));ps=list(permutations(range(4)))
    ambiguous=0;maxgap=F(-1);cases=0;witness=None
    for a in ms:
        for b in ms:
            values=[(mse(a,tuple(b[i] for i in p)),p) for p in ps];cases+=len(values)
            lo=min(values);hi=max(values);gap=hi[0]-lo[0];ambiguous+=gap>0
            if gap>maxgap:maxgap=gap;witness=(a,b,lo,hi)
    a,b,lo,hi=witness
    return dict(marginal_pairs=len(ms)**2,index_pairings=cases,ambiguous_marginal_pairs=ambiguous,maximum_mse_gap=str(maxgap),witness_baseline=a,witness_followup_multiset=b,witness_min=str(lo[0]),witness_max=str(hi[0]),witness_min_pairing=lo[1],witness_max_pairing=hi[1])
if __name__=='__main__':print(json.dumps(run(),indent=2))
