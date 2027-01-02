import itertools,json,subprocess,sys,collections
a=[(i,j) for i in range(3) for j in range(4) if i!=j];d=collections.defaultdict(lambda:[0,0])
for n in range(len(a)+1):
 for es in itertools.combinations(a,n):
  r=[[i==j or (i,j) in es for j in range(4)] for i in range(4)]
  for k,i,j in itertools.product(range(4),repeat=3):r[i][j]|=r[i][k] and r[k][j]
  if r[0][1] and r[0][3]:d[n][int(r[1][3])]+=1
v=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-157-CODE.py']))
assert {x['edges']:[x['not_composable'],x['voice_then_exit']] for x in v}==dict(d)
print('PASS combinations and Boolean Floyd-Warshall closure on all 512 graphs')
