"""Finite ideal-sphere stereology signatures, no biological measurements."""
import json
from itertools import combinations_with_replacement
from collections import defaultdict
def run():
 d=defaultdict(list)
 for n in range(1,9):
  for p in combinations_with_replacement(range(1,6),n):
   d[sum(p),sum(r**3 for r in p)].append(p)
 amb={k:v for k,v in d.items() if len(set(map(len,v)))>1}
 k,v=max(amb.items(),key=lambda item:max(map(len,item[1]))-min(map(len,item[1])))
 return dict(profiles=sum(map(len,d.values())),signature_cells=len(d),count_ambiguous_cells=len(amb),profiles_in_ambiguous_cells=sum(map(len,amb.values())),maximum_count_gap=max(map(len,v))-min(map(len,v)),witness_signature=k,witness_profiles=v)
if __name__=='__main__':print(json.dumps(run(),indent=2))
