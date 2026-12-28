"""Synthetic normalized saturating-response aggregation; no organism-specific parameters."""
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement
import json
def response(x,k):return F(x)/(k+x)
def fixture(k,l,h,p):
    mean=p*l+(1-p)*h
    actual=p*response(l,k)+(1-p)*response(h,k)
    return mean,actual,response(mean,k)-actual
def serial(x):return [str(z) for z in x]
def run():
    out={'fixtures':0,'positive_gap':0,'zero_gap':0,'ranking_comparisons':0,'strict_reversals':0,'equal_mean_unequal_rate':0,'max_gap':'0','max_gap_witness':None,'reversal_witness':None}
    mx=F(0)
    for k in (1,2,4):
        rows=[]
        for l,h in combinations_with_replacement(range(6),2):
            for p in (F(1,4),F(1,2),F(3,4)):
                mean,rate,gap=fixture(k,l,h,p); row=(k,l,h,p,mean,rate,gap)
                rows.append(row);out['fixtures']+=1;out['positive_gap' if gap else 'zero_gap']+=1
                if gap>mx:mx=gap;out['max_gap_witness']=serial(row)
        for a,b in combinations(rows,2):
            out['ranking_comparisons']+=1
            if (a[4]-b[4])*(a[5]-b[5])<0:
                out['strict_reversals']+=1
                if out['reversal_witness'] is None:out['reversal_witness']=[serial(a),serial(b)]
            if a[4]==b[4] and a[5]!=b[5]:out['equal_mean_unequal_rate']+=1
    out['max_gap']=str(mx);return out
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
