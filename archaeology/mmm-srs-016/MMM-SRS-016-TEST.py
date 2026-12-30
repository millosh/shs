import json,subprocess,sys
from fractions import Fraction as F
r=json.loads(subprocess.check_output([sys.executable,'MMM-SRS-016-CODE.py']))
# explicit anonymous label expansion, no individual sample metadata
for k,single,dups,trips in [('charcoal',18,2,1),('animal_bone',43,2,0),('human_bone',28,4,1)]:
 v=[(i,1) for i in range(single)]+[(single+i,2) for i in range(dups)]+[(single+dups+i,3) for i in range(trips)]
 m=sum(t for _,t in v);u=len(v)
 assert r['rows'][k]=={'measurements':m,'listed_repetition_adjusted_units':u,'measurement_share':str(F(m,111)),'adjusted_share':str(F(u,99))}
assert r['conditional_prehistoric_unique_bounds']==[93,99] and r['repeat_excess']==12
print('PASS: explicit anonymous repeat group labels, total 111 measurements; 99 conditional units; six excluded rows.')
