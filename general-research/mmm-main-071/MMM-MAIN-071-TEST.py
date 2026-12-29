import importlib.util,pathlib,collections
p=pathlib.Path(__file__).parent;s=importlib.util.spec_from_file_location('study',p/'MMM-MAIN-071-CODE.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m);r=m.run()
# Aggregate identifies multiset of thresholds (differences including endpoints).
for row in r['rows']:
 t=row['aggregate'];d=[t[0]]+[t[i]-t[i-1] for i in range(1,6)]+[2-t[-1]]
 rec=tuple(j for j in range(7) for _ in range(d[j]));assert rec==tuple(sorted(row['thresholds']))
# Swapped unequal thresholds ambiguous unless they straddle observed position.
assert r['aggregate_classes']==28 and r['aggregate_ambiguous_models']==42
assert r['additional_ambiguous_models']==42-2*4*3
assert r['additional_observation_classes']==28+4*3
print('PASS: discrete difference reconstruction; combinatorial class count; fixed cohort disambiguation')
