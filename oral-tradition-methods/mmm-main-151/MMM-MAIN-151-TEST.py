import json,subprocess,sys,collections
def find(rows,i=0,used=0,links=()):
    if i==4:yield frozenset(links);return
    for j in rows[i]:
        if not (used>>j)&1:yield from find(rows,i+1,used|1<<j,links+((i,j),))
hist=collections.Counter();groups=collections.defaultdict(set)
for mask in range(65536):
    rows=[[j for j in range(4) if mask>>(4*i+j)&1] for i in range(4)]
    m=list(find(rows))
    if m:
        f=len(set.intersection(*(set(x) for x in m)));hist[(len(m),f)]+=1;groups[mask.bit_count(),len(m)].add(f)
r=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-151-CODE.py']))
assert r['histogram']=={f'{a},{b}':n for (a,b),n in sorted(hist.items())}
assert r['groups_vary_forced_links']==sum(len(v)>1 for v in groups.values())
w=r['witness'];assert set(map(int,w['forced_to_mask']))==groups[w['edge_count'],w['matching_count']]
print('PASS: independent recursive row assignment, all 65,536 graphs, exact histograms and witness-group set.')
