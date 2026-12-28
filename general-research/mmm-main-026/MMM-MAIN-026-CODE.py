"""Anonymous abstract task allocation; no actual workers or decision automation."""
from itertools import product
import json
def evaluate(p,a):
    loads=[sum(p[j][i] for j,i0 in enumerate(a) if i0==i) for i in (0,1)]
    return sum(loads),max(loads)
def run():
    counts={"joint_optimum":0,"disjoint_optima":0,"unique_total_min":0}
    witness=None;max_penalty=0
    for p0 in product(range(1,4),repeat=6):
        p=tuple(zip(p0[::2],p0[1::2]))
        rows=[(a,*evaluate(p,a)) for a in product((0,1),repeat=3)]
        S=min(x[1] for x in rows);M=min(x[2] for x in rows)
        total=[x for x in rows if x[1]==S];peak=[x for x in rows if x[2]==M]
        joint=any(x[2]==M for x in total);counts["joint_optimum" if joint else "disjoint_optima"]+=1
        counts["unique_total_min"]+=len(total)==1
        penalty=min(x[1] for x in peak)-S
        max_penalty=max(max_penalty,penalty)
        if not joint and witness is None:witness={"times":p,"min_total":S,"min_peak":M,"total_optima":total,"peak_optima":peak}
    return {"matrices":3**6,"assignments_per_matrix":8,"counts":counts,"max_total_penalty_at_min_peak":max_penalty,"witness":witness}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
