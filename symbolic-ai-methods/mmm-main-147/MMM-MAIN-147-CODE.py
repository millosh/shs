from itertools import product,permutations
from collections import Counter
import json
def cost(ms,order):
    left=15;c=0
    for j in order:c+=left.bit_count();left&=ms[j]
    return c,left
def run():
    h=Counter();w=None;maxgap=-1;orders=tuple(permutations(range(3)))
    for ms in product(range(1,16),repeat=3):
        # Greedy uses smallest surviving intersection, tie by original index.
        left=15;todo=set(range(3));o=[]
        while todo:
            j=min(todo,key=lambda j:((left&ms[j]).bit_count(),j));o.append(j);left&=ms[j];todo.remove(j)
        g,ret=cost(ms,o);best,bo=min((cost(ms,q)[0],q) for q in orders)
        assert all(cost(ms,q)[1]==ret for q in orders)
        gap=g-best;h[gap]+=1
        if gap>maxgap:maxgap=gap;w={'masks':ms,'greedy_order':o,'optimal_order':bo,'greedy_cost':g,'optimal_cost':best,'retained':ret}
    return {'families':15**3,'greedy_minus_optimal_test_count_histogram':dict(sorted(h.items())),'max_gap':maxgap,'witness':w}
if __name__=='__main__':print(json.dumps(run(),indent=2))
