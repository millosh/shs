"""Finite order sensitivity of two-choice cumulative adoption, not historical data."""
from itertools import product
from collections import defaultdict
import json
MARGINS=(-2,-1,1,2)
def endpoint(sequence,k):
    d=0
    for m in sequence:
        score=2*m+k*d
        d += 1 if score>0 or score==0 and m>0 else -1
    return d
def run():
    results={}
    for k in range(4):
        groups=defaultdict(set); traces=defaultdict(dict)
        for seq in product(MARGINS,repeat=5):
            key=tuple(sorted(seq));d=endpoint(seq,k);groups[key].add(d);traces[key].setdefault(d,seq)
        sensitive=[key for key,ds in groups.items() if len(ds)>1]
        maxspan=max(max(ds)-min(ds) for ds in groups.values())
        key=next(x for x in sorted(groups) if max(groups[x])-min(groups[x])==maxspan)
        v=groups[key]
        results[str(k)]={'histories':4**5,'multisets':len(groups),'order_sensitive_multisets':len(sensitive),'max_endpoint_difference':maxspan,'witness':{'multiset':key,'low_sequence':traces[key][min(v)],'low_endpoint':min(v),'high_sequence':traces[key][max(v)],'high_endpoint':max(v)}}
    return {'sequence_length':5,'margins':MARGINS,'feedback_k_results':results}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
