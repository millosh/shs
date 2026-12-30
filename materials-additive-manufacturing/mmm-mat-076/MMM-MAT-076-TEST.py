from collections import defaultdict
from functools import lru_cache
import subprocess,sys,json
r=json.loads(subprocess.check_output([sys.executable,'MMM-MAT-076-CODE.py']))
# Grow connected masks by adding neighbors; Floyd-Warshall and recursive
# decreasing-distance path enumeration, independently from BFS.
neigh={v:{w for w in range(16) if (v%4==w%4 and abs(v-w)==4) or (v//4==w//4 and abs(v-w)==1)} for v in range(16)}
def features(s):
    v=sorted(s);d={(a,b):0 if a==b else 1 if b in neigh[a] else 99 for a in v for b in v}
    for k in v:
        for a in v:
            for b in v:d[a,b]=min(d[a,b],d[a,k]+d[k,b])
    @lru_cache(None)
    def p(a,b):
        if a==b:return 1
        return sum(p(c,b) for c in neigh[a]&s if d[c,b]==d[a,b]-1)
    pairs=[(a,b) for a in v for b in v if a<b]
    key=(4*len(v)-sum(len(neigh[a]&s) for a in v),*sorted((max(a//4 for a in v)-min(a//4 for a in v)+1,max(a%4 for a in v)-min(a%4 for a in v)+1)),sum(d[a,b] for a,b in pairs))
    return key,sum(p(a,b)>1 for a,b in pairs)
sets={frozenset([v]) for v in range(16)}
for n in range(2,9):
    sets={s|{v} for s in sets for v in set().union(*(neigh[a] for a in s))-s}
    if n<6:continue
    groups=defaultdict(set)
    for s in sets:
        k,m=features(s);groups[k].add(m)
    row=r[n-6];assert row['connected_masks']==len(sets) and row['descriptor_groups']==len(groups)
    assert row['ambiguous_groups']==sum(len(v)>1 for v in groups.values())
    assert row['max_multiplicity_gap']==max(max(v)-min(v) for v in groups.values())
    for name in ('min','max'):
        k,m=features(frozenset(row[name+'_mask']));assert list(k)==row['descriptor'] and m==row[name+'_count']
print('PASS: alternate connected-set growth, Floyd-Warshall and recursive path oracle; all 6–8-cell masks and witnesses.')
