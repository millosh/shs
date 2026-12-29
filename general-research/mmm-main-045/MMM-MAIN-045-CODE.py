import itertools,collections,json
PROFILES=list(itertools.product((0,1),repeat=5))
LENS='OCUIF'
def questions(v):
 o,c,u,i,f=v
 return (o and c,o and c and not u,u or (i and f))
def sufficient(v,inds,q):
 return len({questions(w)[q] for w in PROFILES if all(w[i]==v[i] for i in inds)})==1
def run():
 subsets=[s for r in range(6) for s in itertools.combinations(range(5),r)]
 hist=[]; global_sets=[]
 for q in range(3):
  hist.append(dict(sorted(collections.Counter(min(len(s) for s in subsets if sufficient(v,s,q)) for v in PROFILES).items())))
  good=[s for s in subsets if all(sufficient(v,s,q) for v in PROFILES)]
  global_sets.append([''.join(LENS[i] for i in s) for s in good if not any(set(t)<set(s) for t in good)])
 return {'profiles':len(PROFILES),'queries':['form_criterion_aligned','strict_fixture_gate','interpretive_review_flag'],'global_minimum_lens_sets':global_sets,'minimum_local_certificate_size_histograms':hist}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
