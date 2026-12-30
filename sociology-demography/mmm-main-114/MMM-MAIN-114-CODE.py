"""Exact bounded mobility-table enumeration: three ordered abstract categories."""
from itertools import product
import json
def solve():
    rows=[r for r in product(range(4),repeat=3) if sum(r)==3]
    classes={}
    count=0
    for a,b,c in product(rows,repeat=3):
        m=(a,b,c)
        if tuple(map(sum,zip(*m)))!=(3,3,3): continue
        count+=1
        diag=sum(m[i][i] for i in range(3))
        long=m[0][2]+m[2][0]
        classes.setdefault(diag,{}).setdefault(long,m)
    return {'tables':count,'summary_classes':len(classes),'ambiguous_classes':sum(len(x)>1 for x in classes.values()),'classes':{str(d):{'long_counts':sorted(x),'min_witness':x[min(x)],'max_witness':x[max(x)]} for d,x in sorted(classes.items())}}
if __name__=='__main__':print(json.dumps(solve(),sort_keys=True,indent=2))
