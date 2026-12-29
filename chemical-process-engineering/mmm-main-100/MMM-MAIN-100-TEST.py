import json, itertools
from fractions import Fraction as F
from pathlib import Path
d=json.loads(Path('MMM-MAIN-100-RESULTS.json').read_text())
for row in d['initial_states']:
    for o in row['outcomes']:
        # integer arithmetic doubling whole vector at each stage
        x=[int(i in row['initial']) for i in range(4)]
        for a,b in o['order']:
            y=[2*t for t in x];y[a]=y[b]=x[a]+x[b];x=y
        assert [F(t,8) for t in x]==list(map(F,o['final']))
        assert F(sum((t-4)**2 for t in x),256)==F(o['variance'])
    assert row['distinct_variances']==len(set(o['variance'] for o in row['outcomes']))
assert len(d['initial_states'])==6 and d['fixtures']==36
assert d['order_sensitive_states']==sum(r['distinct_variances']>1 for r in d['initial_states'])
print('PASS: 36 integer-numerator replays, conservation and variance checked')
