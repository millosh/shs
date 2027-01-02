from fractions import Fraction as F
import json
d=[F(k,64) for k in (0,7,3,-3,-2)]
rows=[]
for i in range(5):
 r=F(i,20);lo=sum(d)/5-r*(max(d)-min(d));hi=sum(d)/5+r*(max(d)-min(d))
 p=max(hi,0)/(max(hi,0)+max(-lo,0))
 def world(x):
  g=[max((1-x)*v,-x*v) for v in d]
  return sum(g)/5+r*(max(g)-min(g))
 opts=[F(0),F(7,10),F(1)]
 x=min(opts,key=world)
 rows.append({'radius':str(r),'prior_comparator_mix':str(p),'prior_comparator_regret':str(max(p*max(-lo,0),(1-p)*max(hi,0))),'world_comparator_mix':str(x),'world_comparator_regret':str(world(x)),'world_regret_of_prior_mix':str(world(p))})
print(json.dumps({'gains':list(map(str,d)),'rows':rows},indent=2))
