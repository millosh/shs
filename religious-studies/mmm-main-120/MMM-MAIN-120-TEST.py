from datetime import date,timedelta
from collections import Counter
import subprocess,json,sys
# Independently count days from known 1900-01-01 Julian = Gregorian 1900-01-13.
current=date(1900,1,13);counts=Counter();errors=Counter();split={};special=0
for y in range(1900,2401):
 j0=None;m0=None;local=[]
 for m in range(1,13):
  days=[31,29 if y%4==0 else 28,31,30,31,30,31,31,30,31,30,31][m-1]
  for d in range(1,days+1):
   try: off=(current-date(y,m,d)).days
   except ValueError: special+=1
   else:
    if (m,d)==(1,1):j0=off
    if (m,d)==(3,1):m0=off
    local.append(off);counts[off]+=1
   current+=timedelta(days=1)
 if j0!=m0:split[str(y)]=[j0,m0]
 errors['Jan_offset']+=sum(o!=j0 for o in local);errors['Mar_offset']+=sum(o!=m0 for o in local)
r=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-120-CODE.py']))
assert r=={'common_valid_labels':sum(counts.values()),'Julian_only_Feb29':special,'offset_counts':{str(k):v for k,v in counts.items()},'errors_using_constant':dict(errors),'split_years':split}
assert split=={'1900':[12,13],'2100':[13,14],'2200':[14,15],'2300':[15,16]}
print('PASS: independent ordinal-day sweep, 4 split years, both offset error counts and common-label scope.')
