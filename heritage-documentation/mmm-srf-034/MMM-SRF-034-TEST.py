import itertools,subprocess,sys,json
from fractions import Fraction as F
d=json.loads(subprocess.check_output([sys.executable,'MMM-SRF-034-CODE.py']))
assert {tuple(x['workshop_item_counts']) for x in d}=={tuple(sorted(x)) for x in itertools.product(range(1,10),repeat=4) if sum(x)==12}
for x in d:
 labels=[i for i,m in enumerate(x['workshop_item_counts']) for _ in range(m)];draws=list(itertools.combinations(range(12),4))
 assert F(sum(len({labels[i] for i in draw})==4 for draw in draws),len(draws))==F(x['uniform_four_item_all_workshops'])
print('PASS full distinct-record four-subset enumeration')
