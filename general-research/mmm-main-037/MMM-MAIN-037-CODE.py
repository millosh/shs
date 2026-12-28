"""Synthetic visibility/utility; exact 2-objective weighted-sum support."""
from fractions import Fraction as F
from itertools import product,combinations
import json
def nondominated(points,x):
 return not any(y!=x and y[0]>=x[0] and y[1]>=x[1] for y in points)
def interval(points,x):
 lo,hi=F(0),F(1)
 for y in points:
  d=(x[0]-x[1])-(y[0]-y[1]);q=y[1]-x[1]
  if d==0 and q>0:return None
  if d>0:lo=max(lo,F(q,d))
  if d<0:hi=min(hi,F(q,d))
  if lo>hi:return None
 return lo,hi
def run():
 c={k:0 for k in ('triples','pareto_points','unsupported_points','triples_with_unsupported','tie_or_endpoint_only_supported')}
 for pts in combinations(list(product(range(5),repeat=2)),3):
  c['triples']+=1
  missed=0
  for x in pts:
   if not nondominated(pts,x):continue
   c['pareto_points']+=1
   i=interval(pts,x)
   if i is None:c['unsupported_points']+=1;missed+=1
   elif i[0]==i[1]:c['tie_or_endpoint_only_supported']+=1
  c['triples_with_unsupported']+=missed>0
 # recovered 2-item arithmetic, scaled by ten
 pts=[(8,2),(2,8)];c['historical_two_item_winners']=[]
 for w in (F(0),F(1,4),F(1,2),F(3,4),F(1)):
  scores=[w*x+(1-w)*y for x,y in pts];c['historical_two_item_winners'].append([s for s,v in zip('AB',scores) if v==max(scores)])
 return c
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
