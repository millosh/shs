"""Independent overlap combinatorics and link argument (two K3 cycles)."""
import json
from math import comb
from pathlib import Path
x=json.loads(Path('MMM-MAT-040-RESULTS.json').read_text())
expected={}
for k in range(4):
 n=comb(8,4)*comb(4,k)*comb(4,4-k)//2
 expected[k]={'overlap':k,'edge_twice':k<2,'connected':k>0,'vertex_links_cycles':k==0,'unique_faces':k<3,'count':n}
assert x['rows']==list(expected.values())
assert x['pairs']==comb(comb(8,4),2)
assert x['edge_and_connected_but_bad_link']==expected[1]['count']
print('PASS: overlap binomial counts; independent edge/vertex-link combinatorial classification')
