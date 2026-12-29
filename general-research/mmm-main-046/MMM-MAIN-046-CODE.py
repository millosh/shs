import itertools,collections,json
N=6
def study():
 bits=list(itertools.product((0,1),repeat=N))
 strata=collections.defaultdict(collections.Counter)
 for a,b in itertools.product(bits,repeat=2):
  k,l=sum(a),sum(b);d=sum(x!=y for x,y in zip(a,b));strata[k,l][d]+=1
 parity=sum(sum(v.values()) for (k,l),v in strata.items() if k==l)
 exact=sum(v[0] for v in strata.values())
 return {'profiles':len(bits)**2,'rate_parity_profiles':parity,'all_pairs_equal_profiles':exact,'parity_with_pair_disagreement':parity-exact,'strata':[{'counts':[k,l],'minimum_disagreement':min(v),'maximum_disagreement':max(v),'histogram':dict(sorted(v.items()))} for (k,l),v in sorted(strata.items())],'witness':{'A':[1,1,1,0,0,0],'B':[0,0,0,1,1,1]}}
if __name__=='__main__':print(json.dumps(study(),indent=2,sort_keys=True))
