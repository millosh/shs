"""Abstract monotone four-component Boolean output tables; no organism or system design."""
from collections import Counter
import json
def solve():
 n=0;pass1=0;hist=Counter();w={}
 for word in range(1<<16):
  f=[(word>>i)&1 for i in range(16)]
  if any(f[i]>f[i|1<<b] for i in range(16) for b in range(4) if not i&(1<<b)):continue
  n+=1
  if f[0] or not f[15] or not all(f[i] for i in range(16) if i.bit_count()==3):continue
  pass1+=1;pair=sum(f[i] for i in range(16) if i.bit_count()==2);single=sum(f[i] for i in range(16) if i.bit_count()==1);hist[pair,single]+=1;w.setdefault(str(pair),f)
 return {'monotone_tables':n,'same_baseline_and_single_loss_pass':pass1,'two_retained_success_histogram':{str(k):sum(v for (a,b),v in hist.items() if a==k) for k in range(7)},'joint_histogram':{str(k):v for k,v in sorted(hist.items())},'witnesses':w}
if __name__=='__main__':print(json.dumps(solve(),sort_keys=True,indent=2))
