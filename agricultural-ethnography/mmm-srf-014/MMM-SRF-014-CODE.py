"""Conditional sensitivity, not a population estimate; selected survey aggregate."""
from fractions import Fraction as F
import json
def solve():
 # 86 percent nearest whole percentage; upper endpoint exclusive.
 lo,hi=F(855,1000),F(865,1000);q=F(86,100)
 def p(q,r):return q/(q+r*(1-q))
 return {'reported_selected_percent':86,'conditional_q_range':[str(lo),str(hi)],'upper_exclusive':True,'hypothetical_selection_ratio_cases':[{'r':r,'center':str(p(q,r)),'range':[str(p(lo,r)),str(p(hi,r))]} for r in (1,2,5,10)]}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))
