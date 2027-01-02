"""Set-valued hypothesis support and marginal closure on two binary observations."""
import itertools,json
from collections import Counter
def closure(s):
    x={j>>1 for j in s};y={j&1 for j in s}
    return {2*a+b for a in x for b in y}
def census():
    sets=[{i for i in range(4) if m>>i&1} for m in range(1,16)]
    losses=[{'supported':sorted(s),'closure':sorted(closure(s)),'new_false_compatibility':len(closure(s)-s)} for s in sets]
    pairs=[(a,b) for a,b in itertools.combinations(sets,2) if not a&b]
    hidden=[(sorted(a),sorted(b)) for a,b in pairs if closure(a)&closure(b)]
    return {'hypotheses':15,'closure_histogram':dict(sorted(Counter(x['new_false_compatibility'] for x in losses).items())),'disjoint_pairs':len(pairs),'closure_overlap_pairs':len(hidden),'same_closure_disjoint_pairs':sum(closure(a)==closure(b) for a,b in pairs),'hidden_pairs':hidden}
if __name__=='__main__':print(json.dumps(census(),indent=2))
