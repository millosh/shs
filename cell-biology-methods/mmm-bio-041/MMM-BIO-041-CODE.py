from fractions import Fraction as F
import itertools,json
rows=[]
for ms in itertools.combinations_with_replacement(range(1,10),4):
 if sum(ms)!=12:continue
 rho=F(1,2);n=sum(ms);q=len(ms)
 pooled=(n+rho*(sum(m*m for m in ms)-n))/n**2
 equal=(q*rho+(1-rho)*sum(F(1,m) for m in ms))/q**2
 rows.append({'counts':ms,'pooled_variance':str(pooled),'equal_unit_variance':str(equal),'pooled_over_equal':str(pooled/equal)})
print(json.dumps(rows,indent=2))
