import itertools as it, collections as co, json
def compositions(n,k):
 if k==1: yield (n,);return
 for x in range(n+1):
  for tail in compositions(n-x,k-1):yield (x,)+tail
def main():
 bits=list(it.product((0,1),repeat=3)); features=[(0,),(1,),(2,),(0,1),(0,2),(1,2)]
 groups=co.defaultdict(dict)
 for x in compositions(8,8):
  key=tuple(sum(v for v,b in zip(x,bits) if all(b[j] for j in f)) for f in features)
  groups[key][x[-1]]=x
 gap=max(max(g)-min(g) for g in groups.values());k=next(k for k,g in sorted(groups.items()) if max(g)-min(g)==gap);g=groups[k]
 return dict(total_tables=sum(len(g) for g in groups.values()),summary_classes=len(groups),ambiguous=sum(len(g)>1 for g in groups.values()),max_gap=gap,witness=dict(summary=k,low=g[min(g)],high=g[max(g)]),classes=[dict(summary=k,triples=sorted(g)) for k,g in sorted(groups.items())])
if __name__=='__main__':print(json.dumps(main(),indent=2))
