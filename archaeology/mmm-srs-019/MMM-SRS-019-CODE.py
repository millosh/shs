from fractions import Fraction as F
from math import comb
import json
def tail(p):return 5*p**4*(1-p)+p**5
res={str(e):{'rate_ratio':str(F(4,e)),'conditional_tail_if_equal_rates':str(tail(F(e,e+1)))} for e in (1,2,4,8)}
print(json.dumps({'early_count':1,'late_count':4,'exposure_scenarios':res,'reversal_exposure_ratio_threshold':4,'leave_one_out_late_fraction':['3/4','1']},indent=2))
