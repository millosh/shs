"""Exact synthetic journal mutation enumeration, not an operational audit."""
from itertools import product
from collections import Counter
import json
KINDS=("omit","duplicate","both_amount","debit_account","credit_account","one_leg","wrong_id")
def expected(amounts):
    return [(i,side,acct,v) for i,v in enumerate(amounts) for side,acct in ((1,2*i),(-1,2*i+1))]
def mutate(rows,i,kind):
    out=list(rows);a,b=2*i,2*i+1;rid,side,acct,v=out[a]
    if kind=="omit": del out[a:b+1]
    elif kind=="duplicate": out+=out[a:b+1]
    elif kind=="both_amount": out[a]=(rid,side,acct,v+1);out[b]=(rid,-1,acct+1,v+1)
    elif kind=="debit_account": out[a]=(rid,side,6,v)
    elif kind=="credit_account": out[b]=(rid,-1,7,v)
    elif kind=="one_leg": del out[b]
    elif kind=="wrong_id": out[a]=(9,side,acct,v);out[b]=(9,-1,acct+1,v)
    return out
def detections(rows,ref):
    return (sum(s*v for _,s,_,v in rows)!=0,Counter(r[0] for r in rows)!=Counter(r[0] for r in ref),Counter(rows)!=Counter(ref))
def run():
    counts={k:[0,0,0,0] for k in KINDS}
    for amounts in product(range(1,4),repeat=3):
        ref=expected(amounts)
        for i,k in product(range(3),KINDS):
            row=counts[k];row[0]+=1
            for j,hit in enumerate(detections(mutate(ref,i,k),ref),1):row[j]+=hit
    return {"columns":["cases","global_balance","id_multiplicity","exact_reference"],"by_mutation":counts,"totals":[sum(r[i] for r in counts.values()) for i in range(4)]}
if __name__=="__main__": print(json.dumps(run(),indent=2,sort_keys=True))
