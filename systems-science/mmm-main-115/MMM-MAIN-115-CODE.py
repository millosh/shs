"""Abstract permutation-maintenance relation only, not a biological model."""
import itertools,collections,json
def solve():
    counts=collections.Counter();witness={}
    for p in itertools.permutations(range(5)):
        if any(p[i]==i for i in range(5)):continue
        todo=set(range(5));parts=[]
        while todo:
            x=min(todo);n=0
            while x in todo:todo.remove(x);n+=1;x=p[x]
            parts.append(n)
        k=','.join(map(str,sorted(parts)))
        counts[k]+=1;witness.setdefault(k,p)
    return {'vertices':5,'relations':sum(counts.values()),'cycle_type_counts':dict(counts),'witnesses':witness}
if __name__=='__main__':print(json.dumps(solve(),sort_keys=True,indent=2))
