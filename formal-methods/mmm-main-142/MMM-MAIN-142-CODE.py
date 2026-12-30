"""Exact deterministic query complexity on all 3-bit Boolean truth tables."""
import json
from collections import Counter
from functools import lru_cache
from fractions import Fraction
from itertools import combinations
X=tuple(range(8))
def solve(t):
    f=lambda x:(t>>x)&1
    relevant=[i for i in range(3) if any(f(x)!=f(x^(1<<i)) for x in X)]
    @lru_cache(None)
    def go(xs):
        if len({f(x) for x in xs})==1:return 0,0
        cand=[]
        for i in range(3):
            left=tuple(x for x in xs if not x&(1<<i))
            right=tuple(x for x in xs if x&(1<<i))
            if left and right:
                a,b=go(left);c,d=go(right)
                cand.append((1+max(a,c),len(xs)+b+d))
        # independent minimization of worst-case and total path length
        return min(a for a,b in cand),min(b for a,b in cand)
    worst,total=go(X)
    return len(relevant),worst,total
def main():
    hist=Counter(solve(t) for t in range(256))
    mux=sum(((x>>1)&1 if x&1 else (x>>2)&1)<<x for x in X)
    print(json.dumps({'scope':'exact full three-bit cube, uniform distribution, unit queries, known Boolean target','functions':256,'histogram':[{'fixed':a,'adaptive_worst':b,'adaptive_expected':str(Fraction(c,8)),'count':n} for (a,b,c),n in sorted(hist.items())],'worst_improved':sum(n for (a,b,c),n in hist.items() if b<a),'expected_improved':sum(n for (a,b,c),n in hist.items() if c<8*a),'multiplexer':{'truth_table':mux,'fixed_worst_total':solve(mux)}},indent=2))
if __name__=='__main__':main()
