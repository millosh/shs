"""Synthetic autonomous adoption with symmetric pairwise congestion."""
import json
from itertools import product
def evaluate(a,b,k):
    # Dominant-action condition: relative to non-adoption, own increment
    # is a_i if peer abstains, a_i-k if peer adopts.
    scores={(0,0):0,(1,0):a,(0,1):b,(1,1):a+b-2*k}
    opt=max(scores.values())
    both_strict=(a>k and b>k)
    return {"best_total":opt,"joint_total":scores[1,1],
            "both_strictly_dominant":both_strict,
            "strict_dominance_gap":opt-scores[1,1] if both_strict else None,
            "singleton_strictly_better":max(a,b)>scores[1,1]}
def main():
    rows=[(a,b,k,evaluate(a,b,k)) for a,b,k in product(range(1,7),range(1,7),range(5))]
    dominant=[v for a,b,k,v in rows if v["both_strictly_dominant"]]
    gaps=[v["strict_dominance_gap"] for v in dominant]
    return {"scope":"synthetic integer parameter grid; no empirical governance observations",
            "grid_cells":len(rows),"strict_dominant_cells":len(dominant),
            "strictly_suboptimal_dominant_cells":sum(x>0 for x in gaps),
            "max_gap":max(gaps),"example_a4_b5_k3":evaluate(4,5,3),
            "boundary_a4_b5_k2":evaluate(4,5,2),
            "no_coupling_a4_b5_k0":evaluate(4,5,0)}
if __name__=="__main__": print(json.dumps(main(),indent=2,sort_keys=True))
