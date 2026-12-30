import itertools,json,subprocess,sys
from collections import Counter
# Independent enumerate task-to-element pairs, then transpose.
d=Counter()
for cols in itertools.product(list(itertools.combinations(range(4),2)),repeat=4):
 p=[tuple(j for j,c in enumerate(cols) if i in c) for i in range(4)]
 if any(len(a)!=2 for a in p):continue
 n=sum(p[a]!=p[b] for a,b in cols);d[n]+=1
r=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-123-CODE.py']))
assert r['matrices']==sum(d.values()) and r['different_profile_pair_tasks']=={str(k):v for k,v in d.items()}
assert set(d)=={0,4}
print('PASS: transposed column-pair enumeration; only all-identical-in-context or all-differing pairs in tested degree family.')
