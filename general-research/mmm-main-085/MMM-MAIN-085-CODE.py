"""Constructed observation-preserving symbolic endomorphisms."""
from itertools import product
from collections import Counter
import json
def run():
 h=Counter();w={}
 for o in product(range(2),repeat=3):
  for f in product(range(3),repeat=3):
   if any(o[i]!=o[f[i]] for i in range(3)):continue
   k=len(set(o)),len(set(f))
   h[k]+=1;w.setdefault(k,dict(observation=o,transformation=f))
 return {'observations':8,'transformation_space':27,'compatible':sum(h.values()),'histogram':[dict(observed_labels=k,retained_states=j,count=n) for (k,j),n in sorted(h.items())],'nonconstant_witness':{'reversible':{'observation':[0,0,1],'transformation':[0,1,2]},'irreversible':{'observation':[0,0,1],'transformation':[0,0,2]}}}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
