import json
d=json.load(open('MMM-SRF-006-RESULTS.json'))
for r in d['conditional_rows']:
    x=r['exhibited_type_count']
    assert (r['min_collection'],r['max_collection'])==(x,x+23)
    assert r['majority_identified']==(x<=4 or x>=28)
assert d['ambiguous_majority_rows']==23 and len(d['conditional_rows'])==33
print('PASS: 33 closed-form bounds and majority thresholds')
