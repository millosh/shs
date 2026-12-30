import itertools,json,collections
groups=(frozenset(range(4)),frozenset(range(4,8)))
def match(v):
 if not v:yield ();return
 a,*rest=v
 for b in rest:
  for r in match([i for i in rest if i!=b]):yield ((a,b),)+r
cnt=collections.Counter();w={}
for e in match(list(range(8))):
 internal=sum(any(a in g and b in g for g in groups) for a,b in e)
 cnt[internal]+=1;w.setdefault(internal,e)
print(json.dumps({'matchings':sum(cnt.values()),'internal_conflict_edges':dict(sorted(cnt.items())),'witnesses':dict(sorted(w.items())),'cooperative_blocks':[list(sorted(g)) for g in groups]},indent=2))
