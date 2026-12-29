from itertools import combinations,product
from collections import Counter
import json
P=list(combinations(range(4),2))
def graph(rows):
    edges=set(rows);seen=set();components=0
    for v in range(4):
        if v in seen:continue
        components+=1;todo=[v];seen.add(v)
        while todo:
            u=todo.pop()
            for a,b in edges:
                if u in (a,b):
                    w=b if a==u else a
                    if w not in seen:seen.add(w);todo.append(w)
    return len(edges),components
def run():
    counts=Counter();witness={};n=0
    for rows in product(P,repeat=4):
        if Counter(x for row in rows for x in row)!=Counter({i:2 for i in range(4)}):continue
        n+=1;e,c=graph(rows);key=f'{e} edges, {c} components';counts[key]+=1;witness.setdefault(key,rows)
    return dict(row_configurations=len(P)**4,balanced_configurations=n,classes=dict(sorted(counts.items())),witnesses=witness)
if __name__=='__main__':print(json.dumps(run(),indent=2))
