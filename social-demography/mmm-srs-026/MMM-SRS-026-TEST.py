import json,itertools,subprocess,sys
from fractions import Fraction as F
d=json.loads(subprocess.check_output([sys.executable,'MMM-SRS-026-CODE.py']));r={n:(t,c,u) for n,t,c,u in d['rows']}
assert (d['total'],d['total_reported'],d['total_unknown'])==(6526707,356404,109343)
for p in d['pairs']:
 a,b=p['pair'];t,c,u=r[a];v,e,w=r[b]
 corners=[F((c+i*u)*v-(e+j*w)*t,t*v) for i,j in itertools.product((0,1),repeat=2)]
 assert list(map(str,(min(corners),max(corners))))==p['independent_difference_bounds']
 start,end=corners[0],corners[-1]
 cross=-start/(end-start) if end!=start else None
 assert p['common_unknown_rate_crossing']==(str(cross) if cross is not None and 0<=cross<=1 else None)
print('PASS integer cross-product corner checks, common-rate crossing and national totals')
