"""Two-condition utility example with bounded switching cost and noisy signal."""
from fractions import Fraction as F
import json
PAYOFF=((9,7),(2,8))
def expected(q,c):return 9+8*q-c*(q*q+(1-q)**2)
def result():
 rows=[]
 for q in (F(1,2),F(3,4),F(7,8),F(1)):
  p=q*q+(1-q)**2
  rows.append({"q":str(q),"switch_probability":str(p),"zero_cost_expected":str(expected(q,0)),"unit_cost_expected":str(expected(q,1)),"max_cost_to_tie_B":str((expected(q,0)-15)/p)})
 return {"fixed_A":11,"fixed_B":15,"perfect_informed":17,"rows":rows,"strict_switch_rule":"q>3/4 and c < (8*q-6)/(q*q+(1-q)**2), c>=0"}
if __name__=="__main__":print(json.dumps(result(),indent=2,sort_keys=True))
