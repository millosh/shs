import sys,json,subprocess
from fractions import Fraction as F
r=json.loads(subprocess.check_output([sys.executable,'MMM-SRL-016-CODE.py']))
assert sum([10967,3042,149])==14158==r['total_nonempty']
assert 242>229>33 and 33*3042>242*149 and 242*10967>229*3042
assert 33*270>242*34 and 242*429>229*270
assert r['comparative_count_order']==['ADV','ADJ','DET']
assert r['comparative_share_order']==['DET','ADV','ADJ']==r['nonpositive_comparative_share_order']
for k,x,y,z in [('ADJ',229,10538,200),('ADV',242,2772,28),('DET',33,115,1)]:
 s=r['rows'][k]; assert F(s['comparative_share'])==F(x,x+y+z) and F(s['comparative_given_nonpositive'])==F(x,x+z)
print('PASS: cross-multiplication and exact count/denominator consistency.')
