"""Hypothetical noncritical gauge tokens, exact one-dimensional digital clearances."""
from itertools import combinations_with_replacement,permutations,product
import json
def graph(t,s):return [[0<=b-a<=1 for b in s] for a in t]
def run():
    sets=list(combinations_with_replacement(range(1,5),3))
    counts={"perfect_match":0,"universal_fit":0,"local_nonisolated_but_no_match":0,"isolated":0};witness=None
    for t,s in product(sets,repeat=2):
        g=graph(t,s);match=any(all(g[i][p[i]] for i in range(3)) for p in permutations(range(3)))
        local=all(any(row) for row in g) and all(any(g[i][j] for i in range(3)) for j in range(3))
        counts["perfect_match"]+=match;counts["universal_fit"]+=all(all(row) for row in g)
        counts["local_nonisolated_but_no_match"]+=local and not match;counts["isolated"]+=not local
        if local and not match and witness is None:witness={"tokens":t,"openings":s,"adjacency":g}
    return {"cases":len(sets)**2,"sets_per_side":len(sets),"counts":counts,"witness":witness}
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
