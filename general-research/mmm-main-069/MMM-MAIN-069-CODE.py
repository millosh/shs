import itertools as it,collections as co,json
def main():
 g=co.defaultdict(set);h=co.defaultdict(set);gc=co.Counter();hc=co.Counter()
 for p in range(2,11):
  for phase in range(p):
   trace=tuple(int(t%p==phase) for t in range(40))
   g[trace[::4]].add(p);h[(trace[::4],trace[1::4])].add(p);gc[trace[::4]]+=1;hc[(trace[::4],trace[1::4])]+=1
 def summary(d,counts):
  return dict(classes=len(d),ambiguous_profiles=sum(counts[k] for k,v in d.items() if len(v)>1),ambiguous=sum(len(v)>1 for v in d.values()),map=[dict(observations=k,periods=sorted(v)) for k,v in sorted(d.items())])
 nonzero=[(k,v) for k,v in sorted(g.items()) if any(k) and len(v)>1];k,v=nonzero[0]
 return dict(total=sum(range(2,11)),cadence4=summary(g,gc),dual_phase=summary(h,hc),nonzero_ambiguous=len(nonzero),witness=dict(observations=k,periods=sorted(v)))
if __name__=='__main__':print(json.dumps(main(),indent=2))
