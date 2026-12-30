import json,collections
r=json.load(open('MMM-MAIN-127-RESULTS.json'));d=collections.Counter();hist=collections.Counter()
for l in range(8):
 for e in range(8):
  for c in range(8):
   allowed={i for i in range(3) if l & (1<<i)}
   allowed|={3+j for j,m in enumerate((3,5,6)) if e&(1<<j) and c&m==m}
   g=allowed if c==7 else set();p=allowed if c==7 else allowed&{0,1,2}
   a,b=len(allowed-g),len(allowed-p)
   assert not(g-allowed or p-allowed)
   for k,v in [('global_false_negatives',a),('localonly_false_negatives',b),('global_local_false_negatives',len((allowed-g)&{0,1,2})),('global_affected_states',bool(a)),('localonly_affected_states',bool(b))]:d[k]+=v
   hist[f'{a},{b}']+=1
assert r['states']==512 and r['counts']==dict(d) and r['joint_histogram']==dict(hist) and r['false_acceptances']==0
print('PASS independent bitmask set oracle')
