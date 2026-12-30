"""Independent connected growth, boundary segments and row-pair block oracle."""
import json,collections
r=json.load(open('MMM-MAT-057-RESULTS.json'))
nb={i:{j for j in range(16) if abs(i//4-j//4)+abs(i%4-j%4)==1} for i in range(16)}
ss={frozenset((i,)) for i in range(16)}
for _ in range(5):ss={s|{j} for s in ss for i in s for j in nb[i]-s}
d=collections.defaultdict(set)
for s in ss:
    p=sum(4-len(nb[i]&s) for i in s)
    a=[i//4 for i in s];b=[i%4 for i in s];k=f'{p},{max(a)-min(a)+1},{max(b)-min(b)+1}'
    rows=[sum(1<<(i%4) for i in s if i//4==j) for j in range(4)]
    v=sum(((x&y)&((x&y)>>1)).bit_count() for x,y in zip(rows,rows[1:]))
    d[k].add(v)
assert len(ss)==r['connected_masks'] and {k:sorted(v) for k,v in d.items()}=={k:v['complete_2x2_counts'] for k,v in r['classes'].items()}
print('PASS: independent connected-growth and row-mask oracle')
