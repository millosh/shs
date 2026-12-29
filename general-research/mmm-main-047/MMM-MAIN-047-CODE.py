import itertools,collections,json
# 4 role columns: objective, observe, act, review. 3 abstract agents.
def study():
 count=collections.Counter();min_distinct=collections.Counter()
 for masks in itertools.product(range(8),repeat=4):
  permitted=[tuple(i for i in range(3) if v>>i&1) for v in masks]
  if not all(permitted):continue
  count['coverage']+=1
  good=[a for a in itertools.product(*permitted) if a[3]!=a[2] and a[3]!=a[0]]
  if good:
   count['separation_feasible']+=1;min_distinct[min(len(set(a)) for a in good)]+=1
  else:count['coverage_but_infeasible']+=1
  if any(len(set(a))==3 for a in good):count['three_distinct_possible']+=1
 return {'authorization_matrices':8**4,**count,'minimum_distinct_agents_histogram':dict(min_distinct),'witness_masks':[1,7,2,3]}
if __name__=='__main__':print(json.dumps(study(),indent=2,sort_keys=True))
