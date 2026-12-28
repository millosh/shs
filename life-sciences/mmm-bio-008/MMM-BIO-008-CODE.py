"""Artificial molecular-marker measurement reliability; no actual biological data."""
from fractions import Fraction as F
from itertools import product
import json
def slope(beta,err):return F(beta,1+err*err)
def run():
    counts={"strict_reversal":0,"tie":0,"preserved":0};witness=None;common=0
    for low,high,e_low,e_high in product(range(1,5),range(1,5),range(4),range(4)):
        if low>=high:continue
        x,y=slope(low,e_low),slope(high,e_high)
        k="strict_reversal" if x>y else "tie" if x==y else "preserved";counts[k]+=1
        if e_low==e_high:common+=1;assert x<y
        if k=="strict_reversal" and witness is None:witness={"true_slopes":[low,high],"error_amplitudes":[e_low,e_high],"observed_slopes":[str(x),str(y)]}
    return {"cases":sum(counts.values()),"counts":counts,"common_error_preserved":common,"witness":witness}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
