import json
counts={'Acc':5125,'Dat':608,'Gen':8158,'Ins':1085,'Loc':2837,'Nom':5995,'Voc':2}
N=23810;sing=17402; assert sum(counts.values())==N
g,n=counts['Gen'],counts['Nom'];other=N-g-n
best={}
for x in range(g+1):
 lo=max(0,sing-x-other);hi=min(n,sing-x)
 if lo<=hi:
  for y in (lo,hi):best.setdefault(x-y,(x,y))
def fill(v):
 x,y=v;rem=sing-x-y;z={'Gen':x,'Nom':y}
 for k,b in counts.items():
  if k not in z:z[k]=min(rem,b);rem-=z[k]
 assert rem==0
 return z
print(json.dumps({'case_counts':counts,'case_annotated':N,'singular_among_case_annotated':sing,'difference_bounds':[min(best),max(best)],'endpoint_singular_allocations':[fill(best[min(best)]),fill(best[max(best)])]},indent=2))
