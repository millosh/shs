"""Abstract energy bookkeeping; not an electrical device model."""
from fractions import Fraction as F
from itertools import product
import json
def states():
 return [(i,o,l,s) for i,o,l,s in product(range(1,9),range(1,9),range(8),range(8)) if i==o+l+s]
def bounds(rows,keys):
 d={}
 for r in rows:
  k=tuple(r[n] for n in keys);d.setdefault(k,set()).add(F(r[1],r[0]))
 return {','.join(map(str,k)):{'min':str(min(v)),'max':str(max(v)),'distinct':len(v)} for k,v in sorted(d.items())}
def run():
 r=states();return {'states':len(r),'output_only':bounds(r,(1,)),'output_and_storage':bounds(r,(1,3)),'output_and_input':bounds(r,(1,0))}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
