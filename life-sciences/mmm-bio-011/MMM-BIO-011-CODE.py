"""Anonymous synthetic stable-marker selection; no observed participants."""
from itertools import product
from fractions import Fraction as F
import json
def mean(v): return str(sum(v,F(0))/len(v))
def run():
    rows=[(t+e0,t+e1) for t,e0,e1 in product((0,2),(-1,1),(-1,1))]
    def describe(z): return {'n':len(z),'baseline_mean':mean([x for x,y in z]),'repeat_mean':mean([y for x,y in z]),'change_mean':mean([y-x for x,y in z])}
    return {'all':describe(rows),'high_baseline':describe([(x,y) for x,y in rows if x>=2]),'low_baseline':describe([(x,y) for x,y in rows if x<=0]),'latent_change':0}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
