from datetime import date,timedelta
from collections import Counter
import json
def leapj(y):return y%4==0
def mdays(y,m):return (31,28+leapj(y),31,30,31,30,31,31,30,31,30,31)[m-1]
def jdn(y,m,d,julian):
 a=(14-m)//12; y=y+4800-a; m=m+12*a-3
 v=d+(153*m+2)//5+365*y+y//4
 return v-32083 if julian else v-y//100+y//400-32045
err=Counter(); daily=Counter(); special=0; examples={}
for y in range(1900,2401):
 jan=jdn(y,1,1,True)-jdn(y,1,1,False)
 mar=jdn(y,3,1,True)-jdn(y,3,1,False)
 if jan!=mar: examples[str(y)]=[jan,mar]
 for m in range(1,13):
  for d in range(1,mdays(y,m)+1):
   if m==2 and d==29 and not (y%400==0 or y%4==0 and y%100!=0):
    special+=1;continue
   offset=jdn(y,m,d,True)-jdn(y,m,d,False)
   daily[offset]+=1
   err['Jan_offset']+=offset!=jan
   err['Mar_offset']+=offset!=mar
print(json.dumps({'common_valid_labels':sum(daily.values()),'Julian_only_Feb29':special,'offset_counts':dict(sorted(daily.items())),'errors_using_constant':dict(err),'split_years':examples},sort_keys=True,indent=2))
