import json
from fractions import Fraction as F
r=json.load(open('MMM-SRS-020-RESULTS.json'))
s=[11,4,3,9,8,3,17,18,1,8,3,4,1,15,0];n=[12,15,16,11,21,5,18,40,1,14,4,14,1,23,4]
assert r['row_sums']==[sum(s+n),sum(s),sum(n)]==[304,105,199]
assert r['displayed_minus_row_sum']==[22,6,17] and r['displayed_total_minus_trenches']==-1 and r['row_mismatches']==0
for i,t in enumerate((98,30,68)):
 assert F(r['share_by_row_sum'][i]['exact'])==F(t,r['row_sums'][i])
 assert F(r['share_by_displayed'][i]['exact'])==F(t,r['displayed_totals'][i])
for i,t in enumerate((30,68)):
 k=r['row_sums'][i+1];m=r['displayed_totals'][i+1];v=[F(t+x,m) for x in range(m-k+1)]
 assert [F(x['exact']) for x in r['conditional_trench_bounds'][i]]==[min(v),max(v)]
print('PASS separately transcribed trench columns and residual allocation ranges')
