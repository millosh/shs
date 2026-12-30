from itertools import combinations,product
from collections import defaultdict
import json
P=list(product(range(4),repeat=2));A={(1,1),(1,2),(2,1),(2,2)}
def nb(x):return {(x[0]+i,x[1]+j) for i,j in ((1,0),(-1,0),(0,1),(0,-1))}
def conn(m):
 seen={min(m)};q=list(seen)
 for x in q:
  for y in nb(x)&m-seen:seen.add(y);q.append(y)
 return seen==m
g=defaultdict(dict);n=0
for b in combinations(P,4):
 B=set(b)
 if len(A&B)!=1 or not conn(B):continue
 n+=1
 perimeter=sum(len(nb(x)-B) for x in B)
 contacts=sum(len(nb(x)&A) for x in B-A)
 g[perimeter].setdefault(contacts,b)
print(json.dumps({'eligible':n,'A':sorted(A),'groups':[{'perimeter':p,'contacts':sorted(v),'min_witness':v[min(v)],'max_witness':v[max(v)]} for p,v in sorted(g.items())]},indent=2))
