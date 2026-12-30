"""Connected six-cell virtual decoration and cell-center moments."""
import itertools,json
def solve():
 d={};n=0
 for xs in itertools.combinations(range(16),6):
  s={divmod(i,4) for i in xs};q={min(s)}
  while True:
   qq=q|{b for a in q for b in s if sum(abs(x-y) for x,y in zip(a,b))==1}
   if q==qq:break
   q=qq
  if q!=s:continue
  n+=1
  E=sum((a+1,b) in s for a,b in s)+sum((a,b+1) in s for a,b in s)
  coords=list(zip(*s));sums=[sum(v) for v in coords];spans=[max(v)-min(v)+1 for v in coords]
  k=','.join(map(str,[24-2*E,*spans,*sums]))
  m=6*sum(a*a+b*b for a,b in s)-sum(x*x for x in sums)
  d.setdefault(k,{}).setdefault(m,xs)
 return {'masks':n,'classes':len(d),'ambiguous_classes':sum(len(x)>1 for x in d.values()),'ambiguous':{k:{'moment_numerators':sorted(x),'min_witness':x[min(x)],'max_witness':x[max(x)]} for k,x in sorted(d.items()) if len(x)>1}}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))
