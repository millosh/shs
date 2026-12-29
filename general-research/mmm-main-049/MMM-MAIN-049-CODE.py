"""Inert observer/permit flags, no actions or system access."""
from itertools import product
from collections import Counter
import json
def trace(obs):
 s=0;out=[]
 for x in obs:
    if x==2:s=1
    elif x==0:s=0
    out.append(s)
 return tuple(out)
def calculate():
 hist=Counter();total=0;blocked_profile=0;flag_profile=0;blocked=0;asserted=0;escalations=0
 for o in product(range(3),repeat=5):
    alarm=trace(o)
    for permit in product(range(2),repeat=5):
     yes=sum(a and p for a,p in zip(alarm,permit));no=sum(a and not p for a,p in zip(alarm,permit))
     total+=1;blocked+=no;asserted+=yes;blocked_profile+=bool(no);flag_profile+=bool(yes)
     escalations+=sum(x==2 and not p for x,p in zip(o,permit))
     hist[(yes,no)]+=1
 return dict(profiles=total,with_blocked_alarm=blocked_profile,with_permitted_flag=flag_profile,blocked_ticks=blocked,permitted_flag_ticks=asserted,high_without_permit_ticks=escalations,histogram={f'{a},{b}':v for (a,b),v in sorted(hist.items())})
if __name__=='__main__':print(json.dumps(calculate(),indent=2,sort_keys=True))
