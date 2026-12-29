from collections import defaultdict
from itertools import product
import json
def aggregate(x):return tuple(x.count(v) for v in range(6))
def encode(rows):return tuple(sorted(rows))
def decode(rows):return tuple(v for i,v in rows)
def run():
    cells=defaultdict(set);sizes=defaultdict(int)
    for x in product(range(6),repeat=4):
        a=aggregate(x);cells[a].add(x[0]);sizes[a]+=1
        assert decode(encode(reversed(tuple(enumerate(x)))))==x
    key=max(sizes,key=sizes.get)
    return dict(configurations=6**4,aggregate_cells=len(cells),named_item_ambiguous_cells=sum(len(v)>1 for v in cells.values()),maximum_cell_size=sizes[key],largest_cell_counts=key,lossless_keyed_records=6**4)
if __name__=='__main__':print(json.dumps(run(),indent=2))
