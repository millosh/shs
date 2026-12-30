from itertools import combinations
from collections import Counter,defaultdict
import importlib.util
from pathlib import Path
s=importlib.util.spec_from_file_location('q',Path(__file__).with_name('MMM-MAT-071-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
# Generate connected animals by growth, independent from combination/flood fill.
animals={frozenset([x]) for x in m.G};grid=set(m.G)
for _ in range(5):
    animals={S|{x} for S in animals for a,b in S for x in ((a-1,b),(a+1,b),(a,b-1),(a,b+1)) if x in grid-S}
h=defaultdict(Counter)
for S in animals:
    neighbors=lambda x:{(x[0]+1,x[1]),(x[0]-1,x[1]),(x[0],x[1]+1),(x[0],x[1]-1)}
    # Bipartite grid -> maximum independent size equals n - maximum matching.
    L=sorted(x for x in S if sum(x)%2==0)
    def match(i,used):
        if i==len(L):return 0
        return max([match(i+1,used)]+[1+match(i+1,used|{v}) for v in (neighbors(L[i])&S)-used])
    capacity=6-match(0,set())
    key=(len(range(min(x[0] for x in S),max(x[0] for x in S)+1)),len(range(min(x[1] for x in S),max(x[1] for x in S)+1)),sum(len(neighbors(x)-S) for x in S))
    assert capacity==m.alpha(set(S))
    h[key][capacity]+=1
assert len(animals)==496 and h==m.calc()
print('PASS: 496 growth-generated masks, exact bipartite matching oracle (Konig theorem), perimeter and histogram checks.')
