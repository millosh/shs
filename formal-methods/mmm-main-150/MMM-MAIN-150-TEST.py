from fractions import Fraction as F
import subprocess,sys,json
rows=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-150-CODE.py']))
# enumerate actual world costs: 00, 01, 10, 11; route 1 is tested first.
for row in rows:
    lo,hi=row['range']; R=[]
    for k in range(lo,hi+1):
        w=[0]*k+[1]*(4-k)+[2]*(4-k)+[3]*k
        c=[F(sum(2 if t&1 else 5 for t in w),8),F(sum(2 if t&1 else 6 if not t&2 else 3 for t in w),8)]
        R.append([x-min(c) for x in c])
    a=max(r[0] for r in R);b=max(r[1] for r in R)
    assert F(row['pure_regret'])==min(a,b)
    target=a*b/(a+b) if a+b else F(0)
    assert F(row['mixed_regret'])==target
    p=F(row['mixed_p_second']); assert max((1-p)*r[0]+p*r[1] for r in R)==target
    assert all(max((1-q)*r[0]+q*r[1] for r in R)>=target for q in map(lambda i:F(i,120),range(121)))
assert rows[4]['mixed_p_second']=='2/3' and rows[4]['mixed_regret']=='1/3'
print('PASS: 15 interval fixtures, eight world cost enumeration and endpoint lower bound; 121 grid comparisons each.')
