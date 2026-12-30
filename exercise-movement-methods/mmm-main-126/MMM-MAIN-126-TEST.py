import json,itertools,collections
d=collections.defaultdict(list)
for p in itertools.product(range(1,6),repeat=5):
 if len(set(p))!=5:continue
 a=p[0]+p[-1]+sum(abs(p[i]-p[i+1]) for i in range(4))
 b=2*sum(x*x for x in p)-2*sum(p[i]*p[i+1] for i in range(4))
 d[str(a)].append(b)
r=json.load(open('MMM-MAIN-126-RESULTS.json'))
assert r['classes']=={k:[len(v),min(v),max(v)] for k,v in d.items()}
assert r['sequences']==120 and r['ambiguous']==sum(len(set(v))>1 for v in d.values())
print('PASS Cartesian enumeration and expanded square identity')
