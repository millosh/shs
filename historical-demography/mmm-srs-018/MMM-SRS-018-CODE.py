from fractions import Fraction as F
import json
T=3613352;others=[633842,288883,64916];reported=[763,154,68,15]
out={}
for o in (2625632,2625711):
 counts=[o]+others
 out[str(o)]={'sum':sum(counts),'difference_from_total':sum(counts)-T,'exact_percentages':[str(F(100*c,T)) for c in counts],'computed_tenths':[int(F(1000*c,T)+F(1,2)) for c in counts],'published_tenths':reported,'compatible':[F(2*p-1,2)<=F(1000*c,T)<F(2*p+1,2) for c,p in zip(counts,reported)]}
print(json.dumps({'total':T,'readings':out},indent=2))
