import itertools as it,collections as co,json
def main():
 possible=list(it.permutations(range(3),2));counts=co.Counter();w={}
 for bits in it.product((0,1),repeat=6):
  edges=[e for e,b in zip(possible,bits) if b];reach={0}
  for _ in range(3):reach.update(v for u,v in edges if u in reach)
  good=2 in reach;k=(len(edges),good);counts[k]+=1
  w.setdefault(str(k),edges)
 return dict(total=64,quotient_reachable=64,concrete_reachable=sum(v for (n,b),v in counts.items() if b),false_positive=sum(v for (n,b),v in counts.items() if not b),by_edge_count={str(k):v for k,v in sorted(counts.items())},witnesses=w)
if __name__=='__main__':print(json.dumps(main(),indent=2))
