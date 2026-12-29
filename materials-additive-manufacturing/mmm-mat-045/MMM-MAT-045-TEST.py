import importlib.util,collections
s=importlib.util.spec_from_file_location('m','MMM-MAT-045-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
g=collections.defaultdict(set);h=collections.Counter()
for bits in range(65536):
    if bits.bit_count()!=8:continue
    a={(i%4,i//4) for i in range(16) if bits>>i&1}
    q=[min(a)];visited=set(q)
    while q:
        x,y=q.pop()
        for u,v in a-visited:
            if abs(x-u)+abs(y-v)==1:visited.add((u,v));q.append((u,v))
    assert (visited==a)==m.connected(a)
    if visited!=a:continue
    p=32-2*sum(abs(x-u)+abs(y-v)==1 for x,y in a for u,v in a if (x,y)<(u,v))
    w=max(x for x,y in a)-min(x for x,y in a)+1;l=max(y for x,y in a)-min(y for x,y in a)+1
    margin=sum(min(abs(x-u)+abs(y-v) for u,v in a)==1 for x in range(-1,5) for y in range(-1,5))
    assert (p,w,l)==m.summary(a) and margin==len(m.dil(a))-8
    g[p,w,l].add(margin);h[margin]+=1
r=m.census();assert r['connected']==sum(h.values()) and r['histogram']==dict(h) and r['classes']==len(g)
assert r['ambiguous']==sum(len(v)>1 for v in g.values()) and r['maximum_gap']==max(max(v)-min(v) for v in g.values())
print('PASS: all masks independently checked with distance-transform margin and adjacency count.')
