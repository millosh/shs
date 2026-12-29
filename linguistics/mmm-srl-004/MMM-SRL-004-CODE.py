from fractions import Fraction
from collections import defaultdict
from itertools import product
import json
def run():
 g=defaultdict(list)
 for a,b in product(range(1,25),repeat=2):g[round(10*Fraction(a,b))].append((a,b))
 v=g[10];counts=[sum((a>b)-(a<b)==k for a,b in v) for k in (-1,0,1)]
 return {'pairs':576,'rounded_bins':len(g),'one_bin_pairs':len(v),'one_bin_less_equal_greater':counts,'one_bin_min':str(min(Fraction(a,b) for a,b in v)),'one_bin_max':str(max(Fraction(a,b) for a,b in v)),'mixed_direction_bins':sum(len({(a>b)-(a<b) for a,b in v})>1 for v in g.values())}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
