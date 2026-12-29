"""Two anonymous equal-weight compositions at two times; synthetic only."""
from itertools import product
from fractions import Fraction as F
import json
def run():
    zero_turnover=0; strict=0; maxgap=F(0); zero_pooled=0
    for a,b,c,d in product(range(5),repeat=4):
        local=F(abs(c-a)+abs(d-b),8)
        pooled=F(abs(c+d-a-b),8)
        zero_pooled+=pooled==0;zero_turnover+=pooled==0 and local>0;strict+=local>pooled;maxgap=max(maxgap,local-pooled)
    return {'cases':5**4,'zero_pooled':zero_pooled,'zero_pooled_positive_local':zero_turnover,'strict_gap':strict,'max_gap':str(maxgap),'witness':{'before':[[1,0],[0,1]],'after':[[0,1],[1,0]],'pooled_tv':'0','mean_local_tv':'1'}}
if __name__=='__main__': print(json.dumps(run(),sort_keys=True,indent=2))
