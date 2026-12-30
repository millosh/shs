"""Exact anonymous weighted-majority games, no real polity."""
import itertools,collections,json
def solve():
 d={};n=0
 for w in itertools.combinations_with_replacement(range(1,12),5):
  if sum(w)!=15:continue
  n+=1
  wins=[m for m in range(32) if sum(w[i] for i in range(5) if m>>i&1)>=8]
  h=tuple(sum(m.bit_count()==k for m in wins) for k in range(6))
  swings=tuple(sum((m>>i&1) and m^(1<<i) not in wins for m in wins) for i in range(5))
  key=','.join(map(str,h));d.setdefault(key,{}).setdefault(swings,w)
 return {'games':n,'classes':{k:{'profiles':[{'swing_counts':v,'weights':w} for v,w in sorted(x.items())]} for k,x in sorted(d.items())},'ambiguous_classes':sum(len(x)>1 for x in d.values())}
if __name__=='__main__':print(json.dumps(solve(),indent=2,sort_keys=True))
