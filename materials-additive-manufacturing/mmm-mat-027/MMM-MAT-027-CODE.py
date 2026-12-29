"""Dimensionless planar metric, synthetic calibration-token audit."""
from itertools import product
from collections import defaultdict
import json
def run():
    diag=defaultdict(list); full=set()
    for a,c,b in product(range(96,105),range(96,105),range(-4,5)):
        assert a*c>b*b
        d=(a+c+2*b,a+c-2*b)
        diag[d].append((a,b,c))
        full.add((*d,a))
    amb=[v for v in diag.values() if len(v)>1]
    k,v=max(diag.items(),key=lambda x:max(a for a,_,_ in x[1])-min(a for a,_,_ in x[1]))
    return dict(metrics=sum(map(len,diag.values())),diagonal_cells=len(diag),ambiguous_cells=len(amb),metrics_in_ambiguous_cells=sum(map(len,amb)),diagonals_plus_axis_cells=len(full),max_axis_square_gap_units=max(a for a,_,_ in v)-min(a for a,_,_ in v),witness_diagonals=k,witness_profiles=v)
if __name__=='__main__':print(json.dumps(run(),indent=2))
