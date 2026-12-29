from itertools import product
from fractions import Fraction as F
from collections import defaultdict
import json
def risks(p,q):
    s,c,n=F(1),F(0),F(1)
    for a,b in zip(p,q):
        c+=s*F(a,4);s*=1-F(a+b,4);n*=1-F(a,4)
    return c,1-n
def run():
    cells=defaultdict(set); cases=0
    for p in product(range(3),repeat=3):
        for q in product(range(3),repeat=3):
            c,n=risks(p,q);assert c<=n
            cells[p].add(c);cases+=1
    p=max(cells,key=lambda p:max(cells[p])-min(cells[p]))
    return dict(cases=cases,target_sequences=len(cells),ambiguous_sequences=sum(len(v)>1 for v in cells.values()),maximum_gap=str(max(cells[p])-min(cells[p])),witness_target_quarters=p,witness_cumulative_min=str(min(cells[p])),witness_cumulative_max=str(max(cells[p])),witness_net=str(risks(p,(0,0,0))[1]))
if __name__=='__main__':print(json.dumps(run(),indent=2))
