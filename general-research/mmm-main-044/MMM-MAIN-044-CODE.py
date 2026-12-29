import itertools,json,collections
K,R,S,T=5,2,3,5
def viable(d,s=S):
 for x in d:
  if x>s:return False
  s=min(K,s-x+R)
 return True
def aggregate(d): return sum(d)<=S+R*(len(d)-1)
def study():
 groups=collections.defaultdict(collections.Counter)
 for d in itertools.product(range(5),repeat=T):
  groups[sum(d)][('pass' if viable(d) else 'fail')]+=1
 n=5**T
 passed=sum(v['pass'] for v in groups.values())
 naive=sum(sum(v.values()) for k,v in groups.items() if k<=S+R*(T-1))
 mixed=[k for k,v in sorted(groups.items()) if v['pass'] and v['fail']]
 return {'schedules':n,'feasible':passed,'aggregate_admitted':naive,'aggregate_false_admission':naive-passed,'mixed_total_classes':mixed,'witness':{'pass':[2,2,2,2,2],'fail':[0,0,2,4,4]},'by_total':{k:dict(v) for k,v in sorted(groups.items())}}
if __name__=='__main__':print(json.dumps(study(),indent=2,sort_keys=True))
