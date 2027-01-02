import json,sys,subprocess,math
r=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-153-CODE.py']))
# Analytic inclusion-exclusion per field: 2^3+2^3-1 compatible assignments.
# 14 of 15 are known in the merged field. Naive equality accepts all 0/unknown
# and all-present, i.e. 9 per field. All individually incomplete by IE.
c=r['counts']
assert c['triples']==27**3 and c['pairwise_compatible']==c['joint_compatible']==15**3
assert c['joint_complete']==14**3
assert c['naive_false_conflicts']==15**3-9**3
# complete consensus across each field with specified subset of annotators complete: 2*2^(3-s).
assert c['joint_complete_all_individually_incomplete']==14**3-3*8**3+3*4**3-2**3
a,b,c,j=r['witness']
assert all(-1 in u for u in (a,b,c)) and all(set((x,y,z))-{-1}=={v} for x,y,z,v in zip(a,b,c,j))
print('PASS: independent field factorization and inclusion-exclusion exact counts for 19683 ternary triples.')
