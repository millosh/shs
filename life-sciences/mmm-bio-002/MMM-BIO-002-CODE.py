"""Exact estimability on synthetic two-group, two-batch cell means."""
from fractions import Fraction as F
import itertools,json
def rank(rows):
    a=[list(map(F,r)) for r in rows];k=0
    for j in range(3):
        piv=next((i for i in range(k,len(a)) if a[i][j]),None)
        if piv is None: continue
        a[k],a[piv]=a[piv],a[k];v=a[k][j];a[k]=[x/v for x in a[k]]
        for i in range(k+1,len(a)):
            v=a[i][j];a[i]=[x-v*y for x,y in zip(a[i],a[k])]
        k+=1
    return k
def run():
    designs={'confounded':[(0,0),(1,1)],'crossed':[(0,0),(1,0),(0,1),(1,1)],'partial':[(0,0),(1,0),(1,1)]}
    out={}
    for name,cells in designs.items():
        y=[10+2*g+3*b for g,b in cells]
        diff=F(sum(v for (g,b),v in zip(cells,y) if g),sum(g for g,b in cells))-F(sum(v for (g,b),v in zip(cells,y) if not g),sum(not g for g,b in cells))
        # All exact fits in a finite lattice, not an uncertainty interval.
        solutions=[(a,c,d) for a,c,d in itertools.product(range(8,13),range(-2,8),range(-2,8)) if [a+c*g+d*b for g,b in cells]==y]
        out[name]=dict(cells=cells,y=y,rank=rank([(1,g,b) for g,b in cells]),unadjusted_difference=str(diff),fitting_group_coefficients=sorted({c for a,c,d in solutions}),finite_grid_fits=len(solutions))
    return out
if __name__=='__main__': print(json.dumps(run(),indent=2))
