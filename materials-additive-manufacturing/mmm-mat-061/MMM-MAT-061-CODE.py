import itertools,json
from collections import defaultdict
G=list(itertools.product(range(4),repeat=2));D=[(1,0),(-1,0),(0,1),(0,-1)]
def con(s):
 old=set();v={min(s)}
 while v!=old:
  old=v;v=v|{(x+i,y+j) for x,y in v for i,j in D if (x+i,y+j) in s}
 return v==s
def cross(o,a,b):return (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
def hull(points):
 def chain(p):
  q=[]
  for v in p:
   while len(q)>1 and cross(q[-2],q[-1],v)<=0:q.pop()
   q.append(v)
  return q
 p=sorted(points);return chain(p)[:-1]+chain(p[::-1])[:-1]
def feat(s):
 p=sum((x+i,y+j) not in s for x,y in s for i,j in D)
 w=max(x for x,y in s)-min(x for x,y in s)+1;h=max(y for x,y in s)-min(y for x,y in s)+1
 q=hull({(x+i,y+j) for x,y in s for i,j in ((0,0),(1,0),(1,1),(0,1))})
 a=abs(sum(x*v-y*u for (x,y),(u,v) in zip(q,q[1:]+q[:1])))
 return (p,w,h),a
m=defaultdict(dict);n=0
for s in map(set,itertools.combinations(G,6)):
 if con(s):
  n+=1;k,a=feat(s);m[k].setdefault(a,sorted(s))
b={str(k):{'twice_hull_areas':sorted(v),'witnesses':[v[min(v)],v[max(v)]]} for k,v in sorted(m.items()) if len(v)>1}
print(json.dumps({'masks':n,'classes':len(m),'ambiguous_classes':len(b),'ambiguity':b},indent=2,sort_keys=True))
