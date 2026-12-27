"""Three-state evidence gate: offline finite truth table; no authority or execution."""
from itertools import product
from collections import Counter
import json
def gate(criterion,evidence,block):
    if criterion is False or block:return 'FAIL'
    if criterion is True and evidence=='verified':return 'PASS'
    return 'UNKNOWN'
def run():
    rows=[dict(criterion=c,evidence=e,block=b,outcome=gate(c,e,b)) for c,e,b in product((True,False,None),('verified','unverified','missing'),(False,True))]
    counts=Counter(r['outcome'] for r in rows)
    return {'classification':'synthetic exhaustive policy table','rows':rows,'counts':dict(counts),
    'unknown_lost_as_failure':counts['UNKNOWN'],'unknown_lost_as_success':counts['UNKNOWN']}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
