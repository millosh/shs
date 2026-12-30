"""Anonymous capability incidence, no actual biology or operations."""
import itertools,json,collections
def solve():
 rows=list(itertools.combinations(range(4),2));d=collections.Counter();w={};need=[{i,(i+1)%4} for i in range(4)]
 for m in itertools.product(rows,repeat=4):
  if [sum(i in r for r in m) for i in range(4)]!=[2]*4:continue
  a=sum(set(r)==v for r,v in zip(m,need));d[a]+=1;w.setdefault(a,m)
 return {'assignments':sum(d.values()),'autonomous_counts':dict(sorted(d.items())),'witnesses':w,'requirements':[sorted(x) for x in need]}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))
