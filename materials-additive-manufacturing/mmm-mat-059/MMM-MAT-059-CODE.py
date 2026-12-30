import itertools,collections,json
def nbr(i):
 return {j for j in range(16) if abs(i//4-j//4)+abs(i%4-j%4)==1}
def connected(s):
 r={min(s)}
 while True:
  q=r|set().union(*(nbr(v)&s for v in r))
  if q==r:return r==s
  r=q
def rect(s):
 return max((b-a+1)*(d-c+1) for a in range(4) for b in range(a,4) for c in range(4) for d in range(c,4) if all(4*y+x in s for y in range(a,b+1) for x in range(c,d+1)))
D=collections.defaultdict(dict);n=0
for S in itertools.combinations(range(16),6):
 s=set(S)
 if not connected(s):continue
 n+=1
 k=(sum(4-len(nbr(v)&s) for v in s),max(v//4 for v in s)-min(v//4 for v in s)+1,max(v%4 for v in s)-min(v%4 for v in s)+1)
 D[k].setdefault(rect(s),S)
a={','.join(map(str,k)):{'areas':sorted(d),'min_witness':d[min(d)],'max_witness':d[max(d)]} for k,d in sorted(D.items()) if len(d)>1}
print(json.dumps({'masks':n,'classes':len(D),'ambiguous_classes':len(a),'ambiguous':a},indent=2))
