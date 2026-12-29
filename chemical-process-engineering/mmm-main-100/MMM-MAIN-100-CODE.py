"""Finite equal-volume abstract pairwise averaging; no physical process model."""
from itertools import combinations, permutations
from fractions import Fraction as F
import json
EDGES=((0,1),(1,2),(2,3))
def solve():
    result=[]
    for occupied in combinations(range(4),2):
        outcomes=[]
        for order in permutations(EDGES):
            x=[F(i in occupied) for i in range(4)]
            for a,b in order:
                x[a]=x[b]=(x[a]+x[b])/2
            assert sum(x)==2
            v=sum((t-F(1,2))**2 for t in x)/4
            outcomes.append({'order':order,'final':[str(t) for t in x],'variance':str(v)})
        result.append({'initial':occupied,'outcomes':outcomes,'distinct_variances':len(set(o['variance'] for o in outcomes))})
    return {'fixtures':36,'initial_states':result,'order_sensitive_states':sum(r['distinct_variances']>1 for r in result)}
if __name__=='__main__': print(json.dumps(solve(),indent=2))
