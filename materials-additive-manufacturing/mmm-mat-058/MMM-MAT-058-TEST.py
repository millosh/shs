import json,collections,itertools
r=json.load(open('MMM-MAT-058-RESULTS.json'))
nb={i:{j for j in range(16) if abs(i//4-j//4)+abs(i%4-j%4)==1} for i in range(16)}
ss={frozenset([i]) for i in range(16)}
for _ in range(5):ss={s|{j} for s in ss for i in s for j in nb[i]-s}
d=collections.defaultdict(set)
for s in ss:
 p=sum(4-len(nb[i]&s) for i in s);a=[i//4 for i in s];b=[i%4 for i in s]
 k=','.join(map(str,[p,max(a)-min(a)+1,max(b)-min(b)+1,sum(a),sum(b)]))
 # pair-distance identity
 m=sum((i//4-j//4)**2+(i%4-j%4)**2 for i,j in itertools.combinations(s,2))
 d[k].add(m)
assert len(ss)==r['masks'] and len(d)==r['classes'] and {k:sorted(v) for k,v in d.items() if len(v)>1}=={k:v['moment_numerators'] for k,v in r['ambiguous'].items()}
print('PASS: connected growth and pair-distance moment identity')
