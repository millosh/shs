"""Quantifier scope under Boolean and incomplete evidence."""
import itertools as it,collections,json
def evaluate(x):
    return all(x[2*i] or x[2*i+1] for i in range(3)), any(all(x[2*i+j] for i in range(3)) for j in range(2))
def classify(x):
    lo=evaluate(tuple(v==1 for v in x));hi=evaluate(tuple(v!=0 for v in x))
    return tuple('T' if l else 'U' if h else 'F' for l,h in zip(lo,hi))
def run():
    rows=collections.Counter(classify(x) for x in it.product((0,1),repeat=6))
    partial=collections.Counter(classify(x) for x in it.product((0,1,2),repeat=6))
    serialize=lambda c:{','.join(k):v for k,v in sorted(c.items())}
    return {'complete_count':sum(rows.values()),'partial_grid_count':sum(partial.values()),'complete':serialize(rows),'partial_including_complete':serialize(partial),'complete_counterexample':{'matrix':[[1,0],[0,1],[1,0]],'per_endpoint':'T','common_kind':'F'},'partial_example':{'matrix':[[1,0],[2,1],[1,2]],'verdict':classify((1,0,2,1,1,2))}}
if __name__=='__main__':print(json.dumps(run(),indent=2))
