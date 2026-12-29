import itertools as it, collections as co, json
def comp(n):
 return (x for x in it.product(range(n+1),repeat=4) if sum(x)==n)
def main():
 c=list(comp(4));g=co.defaultdict(dict)
 for a,b in it.product(c,repeat=2):
  h=tuple(x+y for x,y in zip(a,b));s=sum((i+1)*x for i,x in enumerate(a))
  # number of correct responses in bins 1 and 2
  g[(h,s)][a[0]+a[1]]=(a,b)
 gap=max(max(v)-min(v) for v in g.values());k=next(k for k,v in sorted(g.items()) if max(v)-min(v)==gap);v=g[k]
 return dict(total=len(c)**2,summary_classes=len(g),ambiguous=sum(len(v)>1 for v in g.values()),max_gap=gap,witness=dict(hist=k[0],correct_time_sum=k[1],low=v[min(v)],high=v[max(v)]),classes=[dict(hist=k[0],correct_time_sum=k[1],early_correct=sorted(v)) for k,v in sorted(g.items())])
if __name__=='__main__':print(json.dumps(main(),indent=2))
