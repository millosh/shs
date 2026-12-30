"""Exact bounds for a three-feature aggregate in the Serbian SET treebank."""
from fractions import Fraction as F
import json
N,D,S,P=10562,9885,7182,10133
def solve():
    # d,s are positive-degree definite and singular counts. Marginals outside P fit N-P.
    lo=hi=None;lower=upper=None;cells=0
    for d in range(max(0,D-(N-P)),min(P,D)+1):
        for s in range(max(0,S-(N-P)),min(P,S)+1):
            # Joint within positive-degree: attainable Frechet ends.
            l=max(0,d+s-P);h=min(d,s)
            cells+=h-l+1
            # Risk difference: Definite fraction among singular vs nonsingular in positive degree.
            for j in (l,h):
                v=F(j,s)-F(d-j,P-s)
                if lo is None or v<lo:lo,lower=v,[d,s,j]
                if hi is None or v>hi:hi,upper=v,[d,s,j]
    return {'frame':N,'Def':D,'Sing':S,'Degree_Pos':P,'projected_feasible_triples':cells,'conditional_difference_min':str(lo),'conditional_difference_max':str(hi),'min_witness_d_s_j':lower,'max_witness_d_s_j':upper}
if __name__=='__main__':print(json.dumps(solve(),indent=2))
