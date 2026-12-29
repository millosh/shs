import itertools as it,collections as co,json
V=list(it.product(range(3),range(4)))
def edge(a,b):return sum(abs(x-y) for x,y in zip(a,b))==1
def connected(s):
 if not s:return False
 reach={min(s)}
 while True:
  next_=reach|{v for v in s if any(edge(v,u) for u in reach)}
  if next_==reach:return reach==s
  reach=next_
def main():
 groups=co.defaultdict(dict);counts=co.Counter()
 for cells in it.combinations(V,6):
  s=set(cells)
  if not connected(s):continue
  edges=sum(edge(a,b) for a,b in it.combinations(cells,2));key=(24-2*edges,max(x for x,y in cells)-min(x for x,y in cells)+1,max(y for x,y in cells)-min(y for x,y in cells)+1)
  costs=[]
  for part in it.combinations(cells,3):
   a=set(part);b=s-a
   if connected(a) and connected(b):costs.append(sum(edge(x,y) for x in a for y in b))
  cost=min(costs) if costs else -1;counts[cost]+=1;groups[key][cost]=cells
 amb=sum(len(g)>1 for g in groups.values());mix=[(k,g) for k,g in sorted(groups.items()) if -1 in g and len(g)>1]
 k,g=mix[0] if mix else next((k,g) for k,g in sorted(groups.items()) if len(g)>1)
 return dict(mask_count=924,connected=sum(counts.values()),cost_counts=dict(sorted(counts.items())),summary_classes=len(groups),ambiguous=amb,mixed_feasibility_classes=len(mix),witness=dict(summary=k,by_cost=g),classes=[dict(summary=k,costs=sorted(g)) for k,g in sorted(groups.items())])
if __name__=='__main__':print(json.dumps(main(),indent=2))
