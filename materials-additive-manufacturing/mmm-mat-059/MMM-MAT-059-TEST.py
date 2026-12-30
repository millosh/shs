import itertools,collections,json,subprocess,sys,pathlib
r=json.loads(subprocess.check_output([sys.executable,str(pathlib.Path(__file__).with_name('MMM-MAT-059-CODE.py'))]))
def add(s):
 for a,b in s:
  for dy,dx in [(0,1),(0,-1),(1,0),(-1,0)]:
   y,x=a+dy,b+dx
   if 0<=y<4 and 0<=x<4 and (y,x) not in s:yield s|{(y,x)}
S={frozenset({(y,x)}) for y in range(4) for x in range(4)}
for _ in range(5):S={t for s in S for t in add(s)}
D=collections.defaultdict(set)
for s in S:
 es=sum(abs(a-c)+abs(b-d)==1 for (a,b),(c,d) in itertools.combinations(s,2))
 k=24-2*es,1+max(y for y,x in s)-min(y for y,x in s),1+max(x for y,x in s)-min(x for y,x in s)
 best=0
 for t in itertools.chain.from_iterable(itertools.combinations(s,i) for i in range(1,7)):
  Y={y for y,x in t};X={x for y,x in t}
  if len(t)==len(Y)*len(X) and max(Y)-min(Y)+1==len(Y) and max(X)-min(X)+1==len(X):best=max(best,len(t))
 D[k].add(best)
assert len(S)==r['masks'] and len(D)==r['classes']
assert {','.join(map(str,k)):sorted(v) for k,v in D.items() if len(v)>1}=={k:v['areas'] for k,v in r['ambiguous'].items()}
print('PASS: connected growth and Cartesian-subset rectangle oracle agree.')
