import itertools,collections,json,math
def triples(p):
 a=[i for i,n in enumerate(p) for _ in range(n)]
 c=collections.Counter(sum(x==y for x,y in itertools.combinations(t,2)) for t in itertools.combinations(a,3))
 return tuple(c[k] for k in (0,1,3))
def study():
 pops=[p for p in itertools.product(range(9),repeat=4) if sum(p)==8]
 g=collections.defaultdict(set)
 for p in pops:
  h=triples(p);g[sum(n*(n-1)//2 for n in p)].add(h)
 a,b=(4,2,1,1),(3,3,2,0)
 return {'labeled_population_vectors':len(pops),'pair_match_classes':len(g),'classes_with_multiple_triple_distributions':sorted(k for k,v in g.items() if len(v)>1),'distinct_triple_histograms':len(set.union(*g.values())),'witness':{'population_a':a,'population_b':b,'pair_matches_each':sum(math.comb(n,2) for n in a),'pair_subsets':28,'triple_subsets':56,'a_triple_histogram_0_1_3':triples(a),'b_triple_histogram_0_1_3':triples(b)}}
if __name__=='__main__':print(json.dumps(study(),indent=2,sort_keys=True))
