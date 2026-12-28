"""Constructed four-coordinate ordinal-label diagnostic; no audio or listeners."""
import json
from itertools import product
def classify(x,t,minimum):
    a=sum(x)>=t;b=min(x)>=minimum
    return "both" if a and b else "sum_only" if a else "floor_only" if b else "neither"
def run():
    cases=list(product(range(1,6),repeat=4));rows=[]
    for t in (12,14,16):
        for floor in (2,3,4):
            c={k:0 for k in ("both","sum_only","floor_only","neither")};w=None
            for x in cases:
                k=classify(x,t,floor);c[k]+=1
                if k=="sum_only" and w is None:w=x
            rows.append({"sum_threshold":t,"floor":floor,"counts":c,"sum_only_witness":w})
    return {"profiles":len(cases),"threshold_pairs":len(rows),"rows":rows}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
