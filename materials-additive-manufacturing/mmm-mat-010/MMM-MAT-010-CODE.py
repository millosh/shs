"""Normalized expected material burden for hypothetical benign print jobs."""
from fractions import Fraction as F
from itertools import product
import json
def run():
    rows=[];counts={"batch_lower":0,"equal":0,"single_lower":0}
    for n,h,ps,pb in product((2,4,8),(F(0),F(1,4),F(1),F(4)),(F(4,5),F(9,10),F(1)),(F(1,2),F(7,10),F(9,10),F(1))):
        single=(h+1)/ps;batch=(h+n)/(n*pb)
        k="batch_lower" if batch<single else "equal" if batch==single else "single_lower";counts[k]+=1
        rows.append({"n":n,"overhead_per_part_mass":str(h),"single_success":str(ps),"batch_success":str(pb),"single_input_per_accepted":str(single),"batch_input_per_accepted":str(batch),"batch_break_even_probability":str(ps*(h+n)/(n*(h+1))),"comparison":k})
    return {"cases":len(rows),"counts":counts,"rows":rows}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
