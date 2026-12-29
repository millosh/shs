"""Digital two-label 3x4 marker: transitions of abstract traversal, no machine paths."""
from itertools import combinations
import json
def solve():
    hist={}; witnesses={}; n=0
    for ones in combinations(range(12),6):
        x=[int(i in ones) for i in range(12)]
        row=[x[i:i+4] for i in range(0,12,4)]
        flat=[v for r in row for v in r]
        snake=[v for i,r in enumerate(row) for v in (r if i%2==0 else r[::-1])]
        c=lambda seq:sum(a!=b for a,b in zip(seq,seq[1:]))
        delta=c(flat)-c(snake)
        hist[delta]=hist.get(delta,0)+1;witnesses.setdefault(delta,row);n+=1
    return {'fixtures':n,'difference_histogram':hist,'witnesses':witnesses}
if __name__=='__main__':print(json.dumps(solve(),indent=2))
