import importlib.util,json, pathlib, itertools
p=pathlib.Path(__file__).parent
spec=importlib.util.spec_from_file_location('study',p/'MMM-MAIN-070-CODE.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
r=m.run()
for row in r['rows']:
 pairs=list(zip(r['fixed_A'],row['b']))
 # Explicit allocation to arms, independent of sign-difference formulation
 ts=[]
 for bits in range(16):
  A=[pair[(bits>>i)&1] for i,pair in enumerate(pairs)]
  B=[pair[1-((bits>>i)&1)] for i,pair in enumerate(pairs)]
  ts.append(abs(sum(A)-sum(B)))
 assert sum(t>=4 for t in ts)==row['tail_count']
assert len({tuple(row['b']) for row in r['rows']})==24 and all(sum(row['differences'])==4 for row in r['rows'])
assert r['min_case']['tail_count']<r['max_case']['tail_count']
print('PASS: direct arm-allocation reference; 24 complete distinct margins; nonidentification witness')
