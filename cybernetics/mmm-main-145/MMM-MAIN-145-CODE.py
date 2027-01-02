"""Static allowable-response repertoire and pairwise-disjoint lower bound."""
from itertools import product,combinations
from collections import Counter
import json
def calc():
    h=Counter()
    for a in product(range(1,8),repeat=4):
        k=min(x.bit_count() for x in range(1,8) if all(x&v for v in a))
        l=max(n for n in range(1,5) if any(all(not (a[i]&a[j]) for i,j in combinations(S,2)) for S in combinations(range(4),n)))
        h[k,l]+=1
    return {'scope':'4 labelled disturbance classes, 3 abstract response types; every nonempty acceptable set allowed, known context; no simultaneous consumption','families':7**4,'histogram':[{'minimum_repertoire':a,'disjoint_lower_bound':b,'count':n} for (a,b),n in sorted(h.items())],'pairwise_bound_strict':sum(n for (a,b),n in h.items() if a>b),'pairwise_compatible_but_no_universal_response':sum(n for (a,b),n in h.items() if b==1 and a>1)}
if __name__=='__main__':print(json.dumps(calc(),indent=2))
