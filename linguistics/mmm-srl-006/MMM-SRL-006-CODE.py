"""Artificial witness dates, strict chronology and possible first observed variant."""
import itertools,json
def solve():
    intervals=list(itertools.combinations_with_replacement(range(3),2))
    h={}; examples={}
    for spans in itertools.product(intervals,repeat=3):
        # A is a source for B, C has no stipulated link. Distinct dates not required for C.
        dates=[d for d in itertools.product(*(range(l,u+1) for l,u in spans)) if d[0]<d[1]]
        first=sorted({i for d in dates for i,t in enumerate(d) if t==min(d)})
        key=''.join('ABC'[i] for i in first) or 'infeasible'
        h[key]=h.get(key,0)+1;examples.setdefault(key,spans)
    return {'fixtures':sum(h.values()),'first_possible_histogram':h,'witnesses':examples}
if __name__=='__main__':print(json.dumps(solve(),indent=2))
