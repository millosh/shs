"""Exact finite synthetic graphs; no human navigation data."""
import itertools as it, json
from collections import deque
N=6
GRAPHS={"path":[(i,i+1) for i in range(N-1)],"cycle":[(i,(i+1)%N) for i in range(N)],"star":[(0,i) for i in range(1,N)]}
def distances(edges):
 adj=[[] for _ in range(N)]
 for a,b in edges:adj[a].append(b);adj[b].append(a)
 d=[]
 for i in range(N):
  a={i:0};q=deque([i])
  while q:
   v=q.popleft()
   for w in adj[v]:
    if w not in a:a[w]=a[v]+1;q.append(w)
  d.append([a[j] for j in range(N)])
 return d
def resolves(d,s):return len({tuple(d[v][w] for w in s) for v in range(N)})==N
def optimal(d,robust=False):
 for k in range(1,N+1):
  s=[list(x) for x in it.combinations(range(N),k) if resolves(d,x) and (not robust or all(resolves(d,tuple(y for y in x if y!=z)) for z in x))]
  if s:return {"minimum":k,"number_optimal":len(s),"example":s[0]}
 raise ValueError("no set")
def result():return {k:{"edges":len(e),"ordinary":optimal(distances(e)),"one_landmark_loss":optimal(distances(e),True)} for k,e in GRAPHS.items()}
if __name__=="__main__":print(json.dumps(result(),indent=2,sort_keys=True))
