from fractions import Fraction as F
import json
d=json.load(open('MMM-SRS-007-RESULTS.json'))
for y,r in d['years'].items():
 h=r['households'];m=F(r['mean_reported']);lo,hi=r['implied_member_count_bounds'];s=r['singleton_households']
 # test exact endpoint rounding and immediate inadmissible neighbours
 def valid(n):return m-F(1,200)<=F(n,h)<m+F(1,200)
 assert valid(lo) and valid(hi) and not valid(lo-1) and not valid(hi+1)
 assert r['member_singleton_percent_bounds']==[round(float(100*F(s,hi)),6),round(float(100*F(s,lo)),6)]
a,b=d['years']['2011'],d['years']['2022'];changes=[100*(F(b['singleton_households'],x)-F(a['singleton_households'],y)) for x in b['implied_member_count_bounds'] for y in a['implied_member_count_bounds']]
assert min(changes)>0 and d['positive_change_certified']
assert [round(float(min(changes)),6),round(float(max(changes)),6)]==d['change_pp_bounds']
print('PASS: exact rounding endpoints and four cross-year contrasts')
