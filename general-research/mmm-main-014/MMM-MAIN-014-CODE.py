"""Exhaustive three-by-three strict matching; no external inputs."""
import itertools as it,json
P=list(it.permutations(range(3)))
PROFILES=[((0,1,2),)*3,((0,1,2),(1,2,0),(2,0,1)),((0,1,2),(0,2,1),(1,0,2))]
def deferred(a,b):
    held={}; nxt=[0]*3; free=[0,1,2]
    while free:
        x=free.pop(0); y=a[x][nxt[x]]; nxt[x]+=1
        if y not in held: held[y]=x
        elif b[y].index(x)<b[y].index(held[y]):
            free.append(held[y]); held[y]=x
        else: free.append(x)
    return tuple(next(y for y in held if held[y]==x) for x in range(3))
def stable(m,a,b):
    return not any(a[x].index(y)<a[x].index(m[x]) and b[y].index(x)<b[y].index(m.index(y)) for x in range(3) for y in range(3))
def cost(m,a,b):return sum(a[x].index(y)+b[y].index(x)+2 for x,y in enumerate(m))
def run():
    rows=[]
    for i,a in enumerate(PROFILES):
        row=dict(profile=i,instances=0,stable_above_unconstrained=0,DA_above_best_stable=0,multiple_stable=0,max_stability_gap=0,max_DA_gap=0)
        for b in it.product(P,repeat=3):
            d=deferred(a,b); s=[m for m in P if stable(m,a,b)]
            assert d in s
            u=min(cost(m,a,b) for m in P); v=min(cost(m,a,b) for m in s); w=cost(d,a,b)
            row['instances']+=1; row['stable_above_unconstrained']+=v>u; row['DA_above_best_stable']+=w>v; row['multiple_stable']+=len(s)>1
            for k,val in [('max_stability_gap',v-u),('max_DA_gap',w-v)]:
                if val>row[k]:
                    row[k]=val; row[k+'_example']={'a':a,'b':b,'DA':d,'unconstrained':u,'best_stable':v,'DA_cost':w}
        rows.append(row)
    return {'rows':rows,'instances':sum(r['instances'] for r in rows)}
if __name__=='__main__':print(json.dumps(run(),indent=2))
