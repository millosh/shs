"""Synthetic anonymous relative composition, two strata, exact quarters."""
from itertools import product
import json
P=[(a,b) for a in range(5) for b in range(a)]
def diff(a,b,c,d,w,z): return a*w+c*(4-w)-b*z-d*(4-z)
def run():
    counts={"reversal":0,"tie":0,"preserved":0};common={"reversal":0,"tie":0,"preserved":0}; witness=None
    for (a,b),(c,d),w,z in product(P,P,range(1,4),range(1,4)):
        delta=diff(a,b,c,d,w,z)
        k="reversal" if delta<0 else "tie" if delta==0 else "preserved"
        counts[k]+=1
        if w==z:common[k]+=1
        if delta<0 and witness is None:witness={"A_quarters":[a,c],"B_quarters":[b,d],"A_weights_quarters":[w,4-w],"B_weights_quarters":[z,4-z],"pooled_A_sixteenths":a*w+c*(4-w),"pooled_B_sixteenths":b*z+d*(4-z)}
    return {"cases":sum(counts.values()),"counts":counts,"common_weight_counts":common,"witness":witness}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
