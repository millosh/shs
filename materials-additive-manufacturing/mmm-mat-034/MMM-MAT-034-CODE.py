import itertools as it,collections as co,json
V=list(it.product(range(3),repeat=2))
def edge(a,b):return sum(abs(x-y) for x,y in zip(a,b))==1
def main():
 masks=[set(c) for c in it.combinations(V,3) if sum(edge(a,b) for a,b in it.combinations(c,2))>=2]
 g=co.defaultdict(dict);counts=co.Counter()
 for a,b,c in it.product(masks,repeat=3):
  j=(len(a&b),len(b&c));u=tuple(sorted(a|b|c));s=sum(j);m=min(j)
  g[(u,s)][m]=[sorted(x) for x in (a,b,c)];counts[m]+=1
 mix=[(k,v) for k,v in sorted(g.items()) if 0 in v and len(v)>1]
 k,v=mix[0]
 return dict(layer_masks=len(masks),total=len(masks)**3,summary_classes=len(g),ambiguous=sum(len(v)>1 for v in g.values()),mixed_zero_positive_classes=len(mix),min_overlap_counts=dict(sorted(counts.items())),witness=dict(union=k[0],total_overlap=k[1],by_min_overlap=v),classes=[dict(union=k[0],total_overlap=k[1],min_values=sorted(v)) for k,v in sorted(g.items())])
if __name__=='__main__':print(json.dumps(main(),indent=2))
