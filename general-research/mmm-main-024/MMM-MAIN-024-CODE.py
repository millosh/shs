"""Finite reference-dependent scoring, not an empirical choice or advice model."""
from itertools import combinations,combinations_with_replacement
import json
OUT=range(-3,4)
def score(l,r):
    return sum(x-r if x>=r else 2*(x-r) for x in l)
def sign(x):return (x>0)-(x<0)
def run():
    lots=list(combinations_with_replacement(OUT,2));rows=[];counts={"strict_reversal":0,"weak_only_or_ties":0,"constant_strict":0,"all_tied":0};dom=0;dom_reversals=0;witness=None
    for a,b in combinations(lots,2):
        z=[sign(score(a,r)-score(b,r)) for r in OUT]
        rev=1 in z and -1 in z
        key="strict_reversal" if rev else "all_tied" if not any(z) else "constant_strict" if len(set(z))==1 else "weak_only_or_ties"
        counts[key]+=1
        dominates=all(x<=y for x,y in zip(a,b)) or all(x>=y for x,y in zip(a,b))
        dom+=dominates;dom_reversals+=dominates and rev
        if rev and witness is None:witness={"a":a,"b":b,"twice_scores_a":[score(a,r) for r in OUT],"twice_scores_b":[score(b,r) for r in OUT],"signs":z}
        rows.append([a,b,z])
    return {"lotteries":len(lots),"pairs":len(rows),"references":list(OUT),"counts":counts,"componentwise_comparable":dom,"comparable_reversals":dom_reversals,"witness":witness}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
