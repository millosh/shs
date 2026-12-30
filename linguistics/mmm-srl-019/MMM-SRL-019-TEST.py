import json
r=json.load(open('MMM-SRL-019-RESULTS.json'))
for name,n,f,v in [('SET',750,535,414),('ParCoLab',1165,786,660)]:
 z=[x for x in range(v+1) if 0<=f-x<=n-v]
 assert r[name]['conditional_count_bounds']==[min(z),max(z)]
 assert r[name]['conditional_percent_bounds']==[100*min(z)/v,100*max(z)/v]
assert r['SET']['conditional_percent_bounds'][0]<r['ParCoLab']['conditional_percent_bounds'][1] and r['SET']['conditional_percent_bounds'][1]>r['ParCoLab']['conditional_percent_bounds'][0]
print('PASS exhaustive nonnegative integer contingency table margins; both orders feasible')
