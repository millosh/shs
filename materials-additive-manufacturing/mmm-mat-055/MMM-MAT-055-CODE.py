from itertools import combinations,permutations
from collections import Counter
def connected(s):
 if not s:return False
 seen={min(s)}
 while True:
  new=seen|{y for x in seen for y in s if abs(x//3-y//3)+abs(x%3-y%3)==1}
  if new==seen:return seen==s
  seen=new
def solve():
 h=Counter();n=0;total=0
 for t in combinations(range(9),6):
  s=set(t)
  if not connected(s):continue
  n+=1;initial=sum(connected(s-{x}) for x in s)
  orders=sum(all(connected(set(p[i:])) for i in range(1,6)) for p in permutations(t))
  h[(initial,orders)]+=1;total+=orders
 return {"connected_masks":n,"total_full_orders":total,"initial_and_orders":{f"{i}:{o}":n for (i,o),n in sorted(h.items())}}

if __name__=="__main__":
 import json
 print(json.dumps(solve(),sort_keys=True,indent=2))
