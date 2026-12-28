"""Offline method-label decision table; never invokes methods or actions."""
from itertools import product
from collections import Counter
import json
def route(consequential,authorized,exact,constraints,semantic,qualified):
    if consequential and not authorized:return "review"
    if exact:return "deterministic"
    if constraints:return "symbolic"
    if semantic and qualified:return "qualified-semantic"
    return "inspect"
def run():
    rows=[];c=Counter();self_disagreement=0
    for flags in product((False,True),repeat=6):
        label=route(*flags);c[label]+=1
        # Counterfactual ordering: inspect semantic/constraint/exact before authority.
        a,b,e,k,s,q=flags
        alternative="qualified-semantic" if s and q else "symbolic" if k else "deterministic" if e else "review" if a and not b else "inspect"
        self_disagreement+=label!=alternative
        rows.append((flags,label,alternative))
    return {"flag_order":["consequential","verified_authority","exact","explicit_constraints","semantic","qualified_semantic"],"counts":dict(c),"cases":len(rows),"alternative_disagreements":self_disagreement,"alternative_bypasses_review":sum(a=="review" and b!="review" for _,a,b in rows)}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
