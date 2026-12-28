"""Static concentration versus label-resolved share change, synthetic."""
from itertools import combinations
import json
N=12
def points():return [(a,b,N-a-b) for a in range(N+1) for b in range(N-a+1)]
def h(p):return sum(x*x for x in p)
def tv_num(p,q):return sum(abs(x-y) for x,y in zip(p,q))//2
def leader(p):
    return p.index(max(p)) if p.count(max(p))==1 else None
def run():
    v=points();c={"equal_hhi":0,"equal_hhi_distinct_sorted_profiles":0,"equal_hhi_changed_unique_leader":0,"equal_hhi_same_unique_leader":0,"equal_hhi_leader_tie":0};mx=0;w=None
    for p,q in combinations(v,2):
        if h(p)!=h(q):continue
        c["equal_hhi"]+=1;d=tv_num(p,q);mx=max(mx,d)
        if sorted(p)!=sorted(q):
            c["equal_hhi_distinct_sorted_profiles"]+=1
            if w is None:w={"p":p,"q":q,"hhi_numerator":h(p),"tv_numerator":d}
        a,b=leader(p),leader(q)
        c["equal_hhi_leader_tie" if a is None or b is None else "equal_hhi_changed_unique_leader" if a!=b else "equal_hhi_same_unique_leader"]+=1
    return {"N":N,"vectors":len(v),"unordered_distinct_pairs":len(v)*(len(v)-1)//2,"counts":c,"maximum_equal_hhi_tv_numerator":mx,"nonpermutation_witness":w}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
