"""Exact finite event-clock orbit enumeration; no music or empirical data."""
import itertools,json
def rotate(s,k,n): return tuple(sorted((x+k)%n for x in s))
def canon(s,n): return min(rotate(s,k,n) for k in range(n))
def run(n=6):
    patterns=list(itertools.combinations(range(n),2))
    pairs=list(itertools.product(patterns,repeat=2))
    groups={}
    for a,b in pairs:
        separate=(canon(a,n),canon(b,n))
        common=min((rotate(a,k,n),rotate(b,k,n)) for k in range(n))
        groups.setdefault(separate,set()).add(common)
    return dict(slots=n,pairs=len(pairs),independent_classes=len(groups),
                common_classes=sum(map(len,groups.values())),
                ambiguous_independent_classes=sum(len(v)>1 for v in groups.values()),
                fibers=sorted(map(len,groups.values())))
if __name__=='__main__': print(json.dumps(run(),indent=2))
