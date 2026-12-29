"""Anonymous count pairs; pseudocount location and scale invariance, no biological samples."""
from fractions import Fraction as F
from itertools import product
import json
def solve():
    records=[]
    for a,b in product(range(5),repeat=2):
        if a+b==0: continue
        for k in (2,3,4):
            # symmetric additive pseudocount of 1 in raw counts versus normalized proportions
            raw=F(a+1,a+b+2); scaled=F(k*a+1,k*(a+b)+2)
            p=F(a,a+b); norm=(p+F(1,10))/F(6,5)
            norm_scaled=(F(k*a,k*(a+b))+F(1,10))/F(6,5)
            records.append([a,b,k,str(raw),str(scaled),str(norm),str(norm_scaled)])
    return {'fixtures':len(records),'raw_scale_changes':sum(r[3]!=r[4] for r in records),'normalized_scale_changes':sum(r[5]!=r[6] for r in records),'records':records}
if __name__=='__main__':print(json.dumps(solve(),indent=2))
