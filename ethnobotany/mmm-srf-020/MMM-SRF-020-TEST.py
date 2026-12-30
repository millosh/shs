import json,itertools
r=json.load(open('MMM-SRF-020-RESULTS.json'));bounds={}
for k,s,c in [('fruit',26,2225),('tea',49,1609),('stew',11,1163)]:
 # Each person must contribute >=1 report and <=s distinct species reports.
 v=[u for u in range(1,634) if u<=c<=u*s]
 bounds[k]=v;assert r['categories'][k]['conditional_participants']==[min(v),max(v)]
 for u in (min(v),max(v)):
  q,rem=divmod(c,u);assert 1<=q<=s and (not rem or q+1<=s)
  rows=[];offset=0
  for i in range(u):
   klen=q+(i<rem);row={(offset+j)%s for j in range(klen)}
   assert len(row)==klen;rows.append(row);offset+=klen
  assert sum(map(len,rows))==c and len(set.union(*rows))==s
assert r['three_report_totals']==4997
for k in itertools.permutations(bounds):assert all(x in bounds[key] for key,x in zip(k,(200,300,400)))
print('PASS feasible row-capacity construction and all six strict participant rankings')
