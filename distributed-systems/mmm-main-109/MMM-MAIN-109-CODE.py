from itertools import combinations,product
from collections import Counter
import json
def run():
 h=Counter();w={}
 # discrete slots 0..5; authority and evidence windows each 3 consecutive slots;
 # local observed time may differ by -1,0,+1; link state is stipulated, not inferred.
 for a,b,t in product(range(4),range(4),range(1,5)):
  for link in (False,True):
   valid=lambda x:a<=x<a+3 and b<=x<b+3
   nominal=valid(t)
   certified=all(valid(x) for x in (t-1,t,t+1))
   h[(nominal,certified,link)]+=1
   if nominal and not certified:w.setdefault(str(link),[a,b,t])
 return {'fixtures':sum(h.values()),'histogram':{','.join(map(str,k)):v for k,v in sorted(h.items())},'nominal_not_certified':sum(v for (n,c,l),v in h.items() if n and not c),'witnesses':w}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
