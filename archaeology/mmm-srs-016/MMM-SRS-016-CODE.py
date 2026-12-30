from fractions import Fraction as F
import json
# 2018 paper Materials and Methods: count of measurements and repeated sets
rows={'charcoal':(25,[2,2,3]),'animal_bone':(47,[2,2]),'human_bone':(39,[2,2,2,2,3])}
n=sum(v[0] for v in rows.values());u=sum(v[0]-sum(k-1 for k in v[1]) for v in rows.values())
result={}
for k,(m,reps) in rows.items():
 unique=m-sum(j-1 for j in reps)
 result[k]={'measurements':m,'listed_repetition_adjusted_units':unique,'measurement_share':str(F(m,n)),'adjusted_share':str(F(unique,u))}
print(json.dumps({'all_measurements':n,'adjusted_units_conditional':u,'repeat_excess':n-u,'rows':result,'prehistoric_context_measurements':105,'other_context_measurements':6,'conditional_prehistoric_unique_bounds':[u-6,u]},sort_keys=True,indent=2))
