import json,subprocess,sys,collections
r=json.loads(subprocess.check_output([sys.executable,'MMM-BIO-042-CODE.py']))
P=set(range(16));N={i:{j for j in P if abs(i//4-j//4)+abs(i%4-j%4)==1} for i in P};A={5,6,9,10}
s={frozenset([i]) for i in P}
for k in range(3):s={b|{j} for b in s for i in b for j in N[i]-b}
g=collections.defaultdict(set);n=0
for B in s:
 if len(B&A)!=1:continue
 n+=1
 edges=sum(len(N[i]&B) for i in B)//2
 g[16-2*edges].add(sum(1 for i in A for j in N[i] if j in B-A))
assert n==r['eligible']
assert g=={x['perimeter']:set(x['contacts']) for x in r['groups']}
print('PASS: connected growth, alternate edge orientation and perimeter oracle')
