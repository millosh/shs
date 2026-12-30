from functools import lru_cache
from collections import defaultdict
import json,subprocess,sys
r=json.loads(subprocess.check_output([sys.executable,'MMM-MAT-077-CODE.py']))
# Independent connected growth, exact minimum tile-cover recursion choosing lowest cell.
# If selecting a 2x2, its top-left must be first available cell.
neigh={v:{w for w in range(16) if (v%4==w%4 and abs(v-w)==4) or (v//4==w//4 and abs(v-w)==1)} for v in range(16)}
@lru_cache(None)
def tiles(bits):
    if not bits:return 0
    low=bits&-bits;v=low.bit_length()-1;z=1+tiles(bits^low)
    if v%4<3 and v//4<3:
        p=low|(low<<1)|(low<<4)|(low<<5)
        if bits&p==p:z=min(z,1+tiles(bits^p))
    return z
def f(s):
    p=sum({v,v+1,v+4,v+5}<=s for v in s if v%4<3 and v//4<3)
    q=4*len(s)-sum(len(neigh[v]&s) for v in s)
    span=sorted((max(v//4 for v in s)-min(v//4 for v in s)+1,max(v%4 for v in s)-min(v%4 for v in s)+1))
    t=tiles(sum(1<<v for v in s));assert (len(s)-t)%3==0
    return (q,*span,p),(len(s)-t)//3
sets={frozenset([v]) for v in range(16)}
for n in range(2,13):
    sets={s|{v} for s in sets for v in set().union(*(neigh[a] for a in s))-s}
    if n<8:continue
    row=r[n-8];g=defaultdict(set)
    for s in sets:
        k,z=f(s);g[k].add(z)
    assert len(sets)==row['connected_masks'] and len(g)==row['groups']
    assert sum(len(z)>1 for z in g.values())==row['ambiguous_groups']
    assert max(max(z)-min(z) for z in g.values())==row['max_patch_count_gap']
    for w in ('min','max'):
        k,z=f(frozenset(row[w+'_mask']));assert list(k)==row['descriptor'] and z==row[w+'_disjoint_patches']
    assert row['part_counts']==[n-3*row['max_disjoint_patches'],n-3*row['min_disjoint_patches']]
print('PASS: independent connected growth and exact tile-cover recursion, all connected masks of 8–12 cells.')
