import json
from fractions import Fraction as F
from math import ceil
# Reported percentages and comparison denominators, nearest hundredth of percent.
source=[(69,6812),(83,4819),(128,3906),(45,4000)]
c=[]
for d,v in source:
 x=[k for k in range(d+1) if F(2*v-1,2)<=F(10000*k,d)<F(2*v+1,2)]
 assert len(x)==1;c+=x
cols=sorted(c,reverse=True);s=sum(cols);out={}
# Degree distribution enumeration, fixed column degrees, sorted row degrees (Gale-Ryser).
for n in (85,86):
 possible=set();w={}
 for n4 in range(min(cols)+1):
  for n3 in range(n-n4+1):
   for n2 in range(n-n3-n4+1):
    n1=s-4*n4-3*n3-2*n2;n0=n-n4-n3-n2-n1
    if min(n0,n1)<0:continue
    hist=[n0,n1,n2,n3,n4]
    if any(sum(cols[:k])>sum(min(k,j)*v for j,v in enumerate(hist)) for k in range(1,5)):continue
    v=n2+n3+n4;possible.add(v);w.setdefault(v,hist)
 out[n]={'min':min(possible),'max':max(possible),'possible_count':len(possible),'witness_degree_histograms':[w[min(possible)],w[max(possible)]]}
print(json.dumps({'overlap_counts':c,'total_overlap_memberships':s,'bounds_by_Pcinja_universe':out},sort_keys=True,indent=2))
