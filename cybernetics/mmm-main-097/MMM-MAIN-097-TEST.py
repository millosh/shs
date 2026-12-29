import runpy,itertools
from collections import defaultdict
m=runpy.run_path('MMM-MAIN-097-CODE.py'); R=m['run']();h=defaultdict(set)
for ds in itertools.product(range(3),repeat=6):
 arrivals=[(2*i+d,2*i) for i,d in enumerate(ds)];a=[t-max([-2]+[g for r,g in arrivals if r<=t]) for t in range(12)]
 assert a==m['ages'](ds) and sum(a)==6+2*sum(ds);h[sum(r<=11 for r,g in arrivals),sum(ds)].add((sum(a),max(a)))
assert len(h)==R['groups'] and sum(len({x[0] for x in v})>1 for v in h.values())==R['ambiguous_sum_age'] and sum(len({x[1] for x in v})>1 for v in h.values())==R['ambiguous_peak_age']
assert max(max(x[0] for x in v)-min(x[0] for x in v) for v in h.values())==R['max_sum_age_gap']
assert max(max(x[1] for x in v)-min(x[1] for x in v) for v in h.values())==R['max_peak_gap']
print('PASS: timestamp-max oracle for every tick of every delay vector; grouped ages verified.')
