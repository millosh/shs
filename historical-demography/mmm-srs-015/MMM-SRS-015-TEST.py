import json,subprocess,sys,pathlib,itertools
from fractions import Fraction as F
r=json.loads(subprocess.check_output([sys.executable,str(pathlib.Path(__file__).with_name('MMM-SRS-015-CODE.py'))]))
M=r['male_counts'];W=r['female_counts'];assert sum(M)==2739739 and sum(W)==2951812 and sum(M)+sum(W)==5691551
for t in (1,2,3):
 d=[]
 for i,j in itertools.product(range(4),repeat=2):
  a=M[:4];b=W[:4];a[i]+=M[4];b[j]+=W[4]
  d.append(F(sum(b[t:]),sum(b))-F(sum(a[t:]),sum(a)))
 assert [str(min(d)),str(max(d))]==r['thresholds'][str(t)]['female_minus_male_bounds']
print('PASS: all 16 extreme unknown allocations per threshold agree.')
