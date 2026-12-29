import json
from fractions import Fraction as F
d=json.load(open('MMM-SRS-006-RESULTS.json'))
for y,r in d['years'].items():
    n=r['total'];g=r['groups_0_4_to_15_19']
    # independent extrema allocate all last-bin persons to age 19 or age 15
    extrema=[sum(g)-g[3],sum(g)]
    assert r['under18_count_bounds']==extrema
    assert list(map(F,r['share_bounds']))==[F(v,n) for v in extrema]
a,b=d['years']['2002'],d['years']['2022']
diff=[F(x)-F(y) for x in b['share_bounds'] for y in a['share_bounds']]
assert min(diff)<0<max(diff) and not d['change_sign_identified']
assert d['change_percentage_point_bounds']==[round(float(min(diff))*100,4),round(float(max(diff))*100,4)]
print('PASS: independent extremal allocation and four rational contrasts')
