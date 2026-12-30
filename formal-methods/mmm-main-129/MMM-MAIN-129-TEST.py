import json,itertools,collections
r=json.load(open('MMM-MAIN-129-RESULTS.json'))
h=collections.Counter()
for f0 in range(3):
 for g0,g1,g2 in itertools.product(range(3),repeat=3):
  g={0:g0,1:g1,2:g2}
  if g[f0]!=2:continue
  h[f'{int(f0!=2)},{int({g0,g1}=={2})}']+=9 # two unconstrained f entries
assert dict(h)==r['contract_group_counts'] and r['map_pairs']==729 and r['composite_success']==sum(h.values()) and r['both_local_contracts']==h['1,1']
print('PASS preimage tally with multiplicity of unconstrained entries')
