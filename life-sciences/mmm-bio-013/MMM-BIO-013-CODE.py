import itertools,collections,json
ROWS=((1,1,0),(1,0,1),(1,-1,0),(1,0,-1))
PARAM=list(itertools.product(range(3,6),range(-2,3),range(-2,3)))
def data(p,phases):return tuple(sum(x*y for x,y in zip(p,ROWS[i])) for i in phases)
def measure():
 out=[]
 for n in range(1,5):
  for ps in itertools.combinations(range(4),n):
   d=collections.defaultdict(list)
   for p in PARAM:d[data(p,ps)].append(p)
   out.append({'phases':ps,'distinct_observation_vectors':len(d),'ambiguous_vectors':sum(len(v)>1 for v in d.values()),'vectors_with_ambiguous_baseline':sum(len({x[0] for x in v})>1 for v in d.values()),'max_equivalence_class':max(map(len,d.values()))})
 return {'parameter_vectors':len(PARAM),'phase_sets':len(out),'rows':out,'witness':{'phases':[0,2],'A':[4,1,0],'B':[4,1,2],'observations':data((4,1,0),(0,2))}}
if __name__=='__main__':print(json.dumps(measure(),indent=2,sort_keys=True))
