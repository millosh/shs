import json,pathlib
result=json.loads(pathlib.Path("MMM-MAIN-112-RESULTS.json").read_text())
from itertools import product
from fractions import Fraction as F
rows=[]
for bits in product(range(2),repeat=8):
 if sum(bits)!=4:continue
 w="".join("AB"[i] for i in bits);s=[]
 for i,d in enumerate((F(3,4),F(1,2))):
  pos=[k for k,b in enumerate(bits) if b==i]
  s.append(sum(F(1,2)*d**(7-k)*F(1,2)**(len(pos)-j-1) for j,k in enumerate(pos)))
 rows.append((w,*s))
assert len(rows)==result["schedules"]==70
for h in (0,3):
 z=[(w,a*F(3,4)**h,b*F(1,2)**h) for w,a,b in rows]
 for v,score in [("sum",lambda a,b:a+b),("min",min)]:
  mx=max(score(a,b) for w,a,b in z)
  assert str(mx)==result["objectives_by_delay"][str(h)][v+"_optimum"]
  assert sorted(w for w,a,b in z if score(a,b)==mx)==sorted(result["objectives_by_delay"][str(h)][v+"_schedules"])

print("PASS: distinct deterministic oracle agrees with all reported values")
