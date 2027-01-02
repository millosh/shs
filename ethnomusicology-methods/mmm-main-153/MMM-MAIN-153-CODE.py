"""Ternary abstract metadata annotations; unknown is not absence."""
from itertools import product
import json
V=list(product((-1,0,1),repeat=3)) # -1 unknown, 0 absent, 1 present
def merge(a,b):
    result=[]
    for x,y in zip(a,b):
        if x>=0 and y>=0 and x!=y:return None
        result.append(max(x,y))
    return tuple(result)
counts={'triples':0,'pairwise_compatible':0,'joint_compatible':0,'joint_complete':0,'naive_false_conflicts':0,'joint_complete_all_individually_incomplete':0};w=None
for a,b,c in product(V,repeat=3):
    counts['triples']+=1
    pair=all(merge(u,v) is not None for u,v in ((a,b),(a,c),(b,c)))
    ab=merge(a,b);joint=None if ab is None else merge(ab,c)
    counts['pairwise_compatible']+=pair;counts['joint_compatible']+=joint is not None
    assert pair==(joint is not None)
    if joint is None:continue
    complete=-1 not in joint;counts['joint_complete']+=complete
    naive=len({tuple(max(0,i) for i in u) for u in (a,b,c)})==1
    counts['naive_false_conflicts']+=not naive
    if complete and all(-1 in u for u in (a,b,c)):
        counts['joint_complete_all_individually_incomplete']+=1
        if w is None:w=[a,b,c,joint]
print(json.dumps({'counts':counts,'witness':w,'symbol_key':{'-1':'unknown','0':'explicitly absent','1':'explicitly present'}},indent=2))
