import json,sys,subprocess,math
from collections import Counter
r=json.loads(subprocess.check_output([sys.executable,'MMM-SRS-032-CODE.py']))
g=r['hypothetical_gaps'];d=r['hypothetical_durations']
# Independent recursive polynomial coefficient over columns (subset recursion).
def poly(i,remaining):
    if not remaining:return Counter({0:1})
    z=Counter()
    for j in remaining:
        for k,v in poly(i+1,remaining-{j}).items():z[k+(g[i]>d[j])]+=v
    return z
h=poly(0,set(range(5)));assert sum(h.values())==math.factorial(5)
for q in r['histogram']:
    k=q['strictly_after_count'];w=q['witness'];assert q['couplings']==h[k] and sorted(w)==d and sum(a>b for a,b in zip(g,w))==k
assert r['minimum_fraction']==min(h)/5 and r['maximum_fraction']==max(h)/5
print('PASS: independent subset recursion and 120 coupling counts, strict inequality witness checks.')
