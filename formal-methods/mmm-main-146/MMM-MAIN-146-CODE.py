from itertools import product
from collections import Counter
import json
def run():
    # each slice in the order (x,y)=(0,0),(0,1),(1,0),(1,1)
    out=Counter();errors=Counter();joint=Counter()
    for f in product(range(2),repeat=8):
        a,b=f[:4],f[4:]
        if a[0]!=a[1] or a[2]!=a[3]:continue
        target_sufficient=b[0]==b[1] and b[2]==b[3]
        e=sum(x!=y for x,y in zip(a,b))
        out['source_sufficient']+=1
        out['target_sufficient']+=target_sufficient
        out['same_predictor']+=e==0
        out['target_sufficient_different_predictor']+=target_sufficient and e>0
        errors[e]+=1;joint[(target_sufficient,e)]+=1
    return {'total_boolean_targets':256,**out,'target_not_sufficient':out['source_sufficient']-out['target_sufficient'],'target_error_numerator_over_4_histogram':dict(sorted(errors.items())),'joint':[{ 'target_sufficient':k[0],'errors':k[1],'count':v} for k,v in sorted(joint.items())]}
if __name__=='__main__':print(json.dumps(run(),indent=2))
