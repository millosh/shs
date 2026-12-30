import runpy
from collections import defaultdict,Counter
m=runpy.run_path('MMM-BIO-039-CODE.py');g=defaultdict(list)
for x in range(256):
    if x.bit_count()!=4:continue
    s=f'{x:08b}'
    k=(int(s[0]),int(s[-1]),*(sum(s[i:i+2]==p for i in range(7)) for p in ('00','01','10','11')))
    # lag2 matching = 6 minus disagreement of shifted mask; run lengths by splitting on zeros
    lag=6-((x^(x>>2))&63).bit_count()
    run=max(map(len,s.split('0')))
    g[k].append((lag,run))
for row in m['census']():
    v=g[tuple(row['key'])];assert len(v)==row['count']
    assert Counter(a for a,b in v)==row['lag2_counts'] and Counter(b for a,b in v)==row['max_run_counts']
assert sum(map(len,g.values()))==70
print('PASS: 256 bit masks, 70 balanced series, independent bit shifts and string run lengths.')
