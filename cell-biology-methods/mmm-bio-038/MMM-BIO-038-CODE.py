"""Synthetic disjoint reference objects; allocation of recovered reference pixels."""
from itertools import product
from fractions import Fraction as F
from collections import Counter
import json
S=(2,3,5,8);TOTAL=sum(S);REC=9
def calc():
    h=Counter()
    minq=maxq=None;lw=uw=None
    for a in product(*(range(s+1) for s in S)):
        if sum(a)!=REC:continue
        q=sum(F(v,s) for v,s in zip(a,S))/len(S)
        k=sum(2*v>=s for v,s in zip(a,S))
        h[k]+=1
        if minq is None or q<minq:minq,lw=q,a
        if maxq is None or q>maxq:maxq,uw=q,a
    return {'object_sizes':S,'recovered_total':REC,'pooled_recall':str(F(REC,TOTAL)),'feasible_count_allocations':sum(h.values()),'objects_at_least_half_covered_histogram':dict(sorted(h.items())),'macro_recall_min':str(minq),'macro_recall_max':str(maxq),'macro_min_witness':lw,'macro_max_witness':uw}
if __name__=='__main__':print(json.dumps(calc(),indent=2))
