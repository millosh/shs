"""Artificial procedural chronology; no legal interpretation or real events."""
from itertools import product
from collections import Counter
import json
T=tuple(range(6)); O=(None,)+T
def classify(response,consider,decision,review):
    if response is not None and response>2:return 'hold-late'
    if not (decision>=2 and review>decision):return 'fail'
    if response is None:return 'pass' if consider is None else 'fail'
    return 'pass' if consider is not None and response<=consider<decision else 'fail'
def run():
    c=Counter();naive=0;false=0
    for r,h,d,v in product(O,O,T,T):
        x=classify(r,h,d,v);c[x]+=1
        accepts=(r is None)==(h is None)
        naive+=accepts;false+=accepts and x!='pass'
    return {'cases':len(O)**2*len(T)**2,'disposition':dict(c),'naive_accepts':naive,'naive_nonpass_accepts':false,'witness_good':classify(1,2,3,4),'witness_bad':classify(1,3,2,4)}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
