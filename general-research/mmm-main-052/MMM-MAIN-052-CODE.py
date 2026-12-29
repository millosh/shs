"""D38: exact finite two-component saturation mixtures; arbitrary units."""
from itertools import combinations_with_replacement,product
from fractions import Fraction as F
from collections import defaultdict
import json
def calculate():
    cells=defaultdict(list)
    for pair in combinations_with_replacement(product(range(1,6),repeat=2),2):
        y=tuple(sum(F(v*s,k+s) for k,v in pair) for s in (1,2,3))
        cells[y[:2]].append((pair,y[2]))
    ambiguous=[(k,v) for k,v in sorted(cells.items()) if len({a[1] for a in v})>1]
    return {'pairs':sum(map(len,cells.values())),'two_point_cells':len(cells),
        'ambiguous_cells':len(ambiguous),'profiles_in_ambiguous_cells':sum(len(v) for k,v in ambiguous),
        'three_point_cells':sum(len({a[1] for a in v}) for v in cells.values()),
        'witness':{'observed':[str(x) for x in ambiguous[0][0]],
            'alternatives':[{'components':p,'third':str(y)} for p,y in ambiguous[0][1]]}}
if __name__=='__main__':print(json.dumps(calculate(),indent=2,sort_keys=True))
