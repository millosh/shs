"""Typed relation query on four public-source-supported relations; no inferred influence."""
import itertools,json
N=('Turing','Church','Veblen','Wittgenstein','Russell')
EDGES=(('Turing','Church','doctorate'),('Church','Veblen','doctorate'),('Turing','Wittgenstein','lecture-attendance'),('Wittgenstein','Russell','philosophical-study'))
def closure(edges,kind=None,undirected=False):
    adj={n:set() for n in N}
    for a,b,k in edges:
        if kind is None or k==kind:
            adj[a].add(b)
            if undirected:adj[b].add(a)
    out=set()
    for n in N:
        seen={n};stack=[n]
        while stack:
            for v in adj[stack.pop()]:
                if v not in seen:seen.add(v);stack.append(v);out.add((n,v))
    return out
def run():
    doctoral=closure(EDGES,'doctorate');flat=closure(EDGES);und=closure(EDGES,undirected=True)
    counts=[]
    for mask in itertools.product((False,True),repeat=4):
        es=tuple(e for i,e in enumerate(EDGES) if mask[i]);d=closure(es,'doctorate');f=closure(es);u=closure(es,undirected=True)
        counts.append((len(d),len(f-d),len(u-d)))
    return {'direct_doctoral_pairs':sorted((a,b) for a,b,k in EDGES if k=='doctorate'),'doctoral_ancestry':sorted(doctoral),'untyped_directional_pairs':sorted(flat),'unsupported_as_doctoral_ancestry':sorted(flat-doctoral),'undirected_distinct_ordered_pairs':len(und),'undirected_unsupported':len(und-doctoral),'edge_subset_count':len(counts),'subsets_directional_extra':sum(b>0 for a,b,c in counts),'subsets_undirected_extra':sum(c>0 for a,b,c in counts)}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
