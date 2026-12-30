import json,decimal
from decimal import Decimal as D
decimal.getcontext().prec=40
r=json.load(open('MMM-SRF-018-RESULTS.json'));t=D(100)**(D(1)/D(3))
expected={'similar':t*t,'fixed_height':D(120)/3,'fixed_radius':D(201)/3}
for k,v in expected.items():
 m=r['models'][k]
 assert abs(D(str(m['surface_ratio']))-v)<D('1e-9')
 assert abs(D(str(m['surface_per_volume_ratio']))-v/100)<D('1e-9')
 assert abs(D(str(m['radius_ratio']))**2*D(str(m['height_ratio']))-100)<D('1e-7')
print('PASS independent high-precision dimensional-scaling identities')
