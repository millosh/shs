"""Virtual square-cell decorative design geometry, no physical performance."""
import itertools,collections,json
N=4
def adj(p):
 x,y=p;return ((x-1,y),(x+1,y),(x,y-1),(x,y+1))
def connected(s):
 seen={next(iter(s))};q=list(seen)
 for p in q:
  for v in adj(p):
   if v in s and v not in seen:seen.add(v);q.append(v)
 return len(seen)==len(s)
def features(s):
 n=len(s);X=sum(x for x,y in s);Y=sum(y for x,y in s)
 A=n*sum(x*x for x,y in s)-X*X;B=n*sum(y*y for x,y in s)-Y*Y;C=n*sum(x*y for x,y in s)-X*Y
 key=(max(x for x,y in s)-min(x for x,y in s)+1,max(y for x,y in s)-min(y for x,y in s)+1,sum(v not in s for p in s for v in adj(p)),X,Y,A+B)
 return key,(A-B)**2+4*C*C
def run(n):
 g=collections.defaultdict(dict);count=0
 for tup in itertools.combinations(itertools.product(range(4),repeat=2),n):
  s=set(tup)
  if not connected(s):continue
  count+=1;k,d=features(s);g[k].setdefault(d,sorted(s))
 varied=[(k,v) for k,v in sorted(g.items()) if len(v)>1]
 return {'n':n,'masks':count,'classes':len(g),'varying_anisotropy_classes':len(varied),'witness':{'descriptor':varied[0][0],'discriminant_to_mask':varied[0][1]} if varied else None}
if __name__=='__main__':print(json.dumps([run(n) for n in (6,7,8)],indent=2))
