import json
from decimal import Decimal as D,ROUND_HALF_UP
r=json.load(open('MMM-SRS-018-RESULTS.json'));T=3613352
for o in (2625632,2625711):
 v=r['readings'][str(o)];counts=[o,633842,288883,64916]
 assert v['sum']==sum(counts) and v['difference_from_total']==sum(counts)-T
 q=[int((D(n)*1000/D(T)).quantize(D(1),rounding=ROUND_HALF_UP)) for n in counts]
 assert q==v['computed_tenths'] and v['compatible']==[a==b for a,b in zip(q,[763,154,68,15])]
assert sum([2625711,633842,288883,64916])==T
print('PASS independent Decimal rounding and total reconciliation')
