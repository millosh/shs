import itertools,json
from collections import defaultdict,Counter
N=16
adj=[sum(1<<j for j in range(N) if abs(i//4-j//4)+abs(i%4-j%4)==1) for i in range(N)]
def connected(mask):
    if not mask:return False
    reached=mask&-mask
    while True:
        a=reached;front=reached
        while front:
            u=front&-front;front-=u;a|=adj[u.bit_length()-1]&mask
        if a==reached:return a==mask
        reached=a
def census(n):
    classes=defaultdict(list)
    for cells in itertools.combinations(range(N),n):
        s=sum(1<<i for i in cells)
        if not connected(s):continue
        width=max(i%4 for i in cells)-min(i%4 for i in cells)+1
        height=max(i//4 for i in cells)-min(i//4 for i in cells)+1
        p=4*n-sum((adj[i]&s).bit_count() for i in cells)
        art=sum(not connected(s^(1<<i)) for i in cells)
        pairs=sum(not connected(s^(1<<i)^(1<<j)) for i,j in itertools.combinations(cells,2))
        classes[width,height,p,art].append((pairs,s))
    return [{'group':k,'count':len(v),'min_pair_disconnect':min(v)[0],'max_pair_disconnect':max(v)[0],'min_mask':min(v)[1],'max_mask':max(v)[1]} for k,v in sorted(classes.items())]
if __name__=='__main__':print(json.dumps({n:census(n) for n in (6,7)},indent=2))
