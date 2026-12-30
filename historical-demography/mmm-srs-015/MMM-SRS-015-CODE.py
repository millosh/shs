import json
from fractions import Fraction as F
M=(110031,450544,1599987,567960,11217)
W=(247375,562523,1420971,709436,11507)
def bounds(a,t):
 return F(sum(a[t:4]),sum(a)),F(sum(a[t:]),sum(a))
out={}
for t in (1,2,3):
 m,w=bounds(M,t),bounds(W,t);d=(w[0]-m[1],w[1]-m[0])
 out[t]={'male_bounds':[str(x) for x in m],'female_bounds':[str(x) for x in w],'female_minus_male_bounds':[str(x) for x in d],'percentage_point_bounds':[round(100*float(x),6) for x in d]}
print(json.dumps({'male_counts':M,'female_counts':W,'totals':[sum(M),sum(W)],'thresholds':out},indent=2))
