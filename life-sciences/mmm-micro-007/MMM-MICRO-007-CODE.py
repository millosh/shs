"""Equal-total anonymous community count profiles; no organism data."""
from itertools import combinations
import json
N=4
def profiles():return [(a,b,c,N-a-b-c) for a in range(N+1) for b in range(N-a+1) for c in range(N-a-b+1)]
def dist(p,q):return sum(abs(a-b) for a,b in zip(p,q))//2
def coarse(p):return (p[0]+p[1],p[2]+p[3])
def run():
    v=profiles();counts={"same_distance":0,"strict_loss_positive":0,"fully_masked":0};hist={};w=None
    for p,q in combinations(v,2):
        f,g=dist(p,q),dist(coarse(p),coarse(q));assert f>=g
        k="same_distance" if f==g else "fully_masked" if g==0 else "strict_loss_positive";counts[k]+=1
        hist[str(f-g)]=hist.get(str(f-g),0)+1
        if f==4 and g==0 and w is None:w={"fine":[p,q],"coarse":[coarse(p),coarse(q)],"fine_distance_numerator":f,"coarse_distance_numerator":g}
    return {"total":N,"profiles":len(v),"pairs":len(v)*(len(v)-1)//2,"counts":counts,"loss_numerator_histogram":hist,"max_loss_witness":w}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
