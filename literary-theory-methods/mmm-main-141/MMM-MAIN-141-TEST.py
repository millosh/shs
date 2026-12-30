import json,subprocess,sys
d=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-141-CODE.py']))
# Condition on comment date: independently calculate before/not-before counts for each edition.
h={'00':0,'01':0,'10':0,'11':0}
for c in (2,3):
 a=max(0,min(3,c-1)-1+1);b=max(0,min(4,c-1)-2+1)
 for i,j in ((0,0),(0,1),(1,0),(1,1)):
  h[f'{i}{j}']+=(a if i else 3-a)*(b if j else 3-b)
assert h==d['strict_prior_eligibility'] and sum(h.values())==18
assert d['formal_repeated_subject']==[True,False]
print('PASS strict predate feasibility checked by conditional product counts; explicit formal contrast')
