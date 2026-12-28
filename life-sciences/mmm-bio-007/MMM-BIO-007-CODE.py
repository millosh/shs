"""Exact randomization comparison with duplicated anonymous unit values."""
from itertools import combinations
from collections import Counter
from fractions import Fraction as F
import json
def distribution(v,k):
    total=sum(v)
    return Counter(abs(2*sum(v[i] for i in idx)-total) for idx in combinations(range(len(v)),k))
def pval(d,t):return F(sum(n for k,n in d.items() if k>=t),sum(d.values()))
def run():
    v=tuple(range(6));rep=tuple(a for a in v for _ in range(2))
    d=distribution(v,3);rd=distribution(rep,6)
    hist=Counter();rows=[]
    for idx in combinations(range(6),3):
        z=abs(2*sum(v[i] for i in idx)-sum(v))
        p=pval(d,z);q=pval(rd,2*z)
        hist[str(p),str(q)]+=1
        rows.append({"unit_labels":idx,"unit_p":str(p),"row_p":str(q),"row_smaller":q<p})
    return {"unit_assignments":len(rows),"row_permutations":sum(rd.values()),"unit_rejections_at_1_20":sum(F(r["unit_p"])<=F(1,20) for r in rows),"invalid_row_rejections_at_1_20":sum(F(r["row_p"])<=F(1,20) for r in rows),"row_smaller":sum(r["row_smaller"] for r in rows),"p_pairs":[{"unit":a,"row":b,"count":n} for (a,b),n in sorted(hist.items())],"rows":rows}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
