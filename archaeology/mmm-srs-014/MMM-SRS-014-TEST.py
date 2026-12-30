import json
r=json.load(open('MMM-SRS-014-RESULTS.json'));a,b=r['start_interval_BCE']
for x in r['end_components']:
 c,d=x['end_interval_BCE']
 elapsed={s-e for s in range(b,a+1) for e in range(d,c+1) if s>=e}
 assert [min(elapsed),max(elapsed)]==x['duration_if_ordered'] and len(elapsed)==max(elapsed)-min(elapsed)+1
# exact mass via 1000 probability units, feasible 2x2 joint tables
m=r['start_mass_tenths_percent'];n=sum(x['end_mass_tenths_percent'] for x in r['end_components'])
valid=[k for k in range(1001) if min(k,m-k,n-k,1000-m-n+k)>=0]
assert [min(valid),max(valid)]==r['conditional_joint_mass_bounds_tenths_percent']
print('PASS: integer-calendar-year and feasible mass-table oracle')
