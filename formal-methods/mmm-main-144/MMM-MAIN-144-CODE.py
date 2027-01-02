"""Exact typed navigation on anonymous 4-node ordered DAGs."""
from itertools import product,combinations
from collections import Counter,deque
import json
E=tuple(combinations(range(4),2));LABELS='0LAI' # absent, lineage, analogy, implementation
def distances(labels):
    g={e:t for e,t in zip(E,labels)}
    def bfs(typed):
        q=deque([(0,0)]);seen={0}
        while q:
            u,d=q.popleft()
            if u==3:return d
            for v in range(u+1,4):
                l=g[u,v]
                ok=(l=='I' if v==3 else l=='L') if typed else l!='0'
                if ok and v not in seen:seen.add(v);q.append((v,d+1))
        return None
    return bfs(False),bfs(True)
def calc():
    h=Counter(distances(x) for x in product(LABELS,repeat=len(E)))
    return {'family':'all forward-edge assignments on ordered 4-vertex DAG; L* I ending at designated artifact; analogy is noncertifying','graphs':4**len(E),'untyped_reachable':sum(n for (a,b),n in h.items() if a is not None),'typed_reachable':sum(n for (a,b),n in h.items() if b is not None),'untyped_only':sum(n for (a,b),n in h.items() if a is not None and b is None),'typed_longer':sum(n for (a,b),n in h.items() if b is not None and b>a),'histogram':[{'untyped':a,'typed':b,'count':n} for (a,b),n in sorted(h.items(),key=lambda x:str(x[0]))]}
if __name__=='__main__':print(json.dumps(calc(),indent=2))
