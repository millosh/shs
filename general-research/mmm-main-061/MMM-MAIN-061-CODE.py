from itertools import product
from collections import defaultdict
import json
def run():
    cells=defaultdict(lambda:[0,0]); witnesses={}
    for bits in product((0,1),repeat=12):
        counts=tuple(sum(bits[i*3+j] for i in range(4)) for j in range(3))
        well_formed=all(c==2 for c in counts)
        n=sum(bits);cells[n][0]+=1;cells[n][1]+=well_formed
        if n==6:witnesses.setdefault('valid' if well_formed else 'invalid',counts)
    return dict(typed_configurations=4096,binary_contract_valid=sum(v[1] for v in cells.values()),binary_contract_invalid=sum(v[0]-v[1] for v in cells.values()),six_edge_total=cells[6][0],six_edge_valid=cells[6][1],six_edge_invalid=cells[6][0]-cells[6][1],witness_degrees=witnesses,edge_count_cells=dict(sorted(cells.items())))
if __name__=='__main__':print(json.dumps(run(),indent=2))
