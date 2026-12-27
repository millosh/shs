"""Exact synthetic variance with repeated measurements; not biomarker or clinical data."""
from itertools import product
from fractions import Fraction as F
import json
def row(n):
    es=list(product((-2,2),repeat=n))
    u=[F(sum(e),n) for e in es]
    c=[x+b for x in u for b in (-3,3)]
    mean=lambda a:sum(a,F(0))/len(a)
    mse=lambda a:mean([v*v for v in a])
    return {'replicates':n,'independent_mse':str(mse(u)),'shared_offset_mse':str(mse(c)),'mean_independent':str(mean(u)),'mean_shared':str(mean(c))}
def run():return {'classification':'synthetic arbitrary units, not human data or epigenetic clock prediction','rows':[row(n) for n in (1,2,4,8)]}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
