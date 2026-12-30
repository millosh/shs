# Independent explicit incidence-set check, not construction code.
import subprocess,sys,json
from itertools import combinations
x=json.loads(subprocess.check_output([sys.executable,'MMM-MICRO-039-CODE.py']))
def verify(matrix):
 r=[set(n for n,flag in zip('ABCD',row) if flag) for row in matrix]
 cols={n:{i for i,s in enumerate(r) if n in s} for n in 'ABCD'}
 freq=lambda names:len(set.intersection(*(cols[n] for n in names)))
 return sorted(map(len,r)),[freq(n) for n in 'ABCD'],[freq(pair) for pair in combinations('ABCD',2)],freq('ABC'),freq('ABD'),freq('AB')
a,b=map(verify,[x['positive_rows'],x['negative_rows']])
assert a[:3]==b[:3] and a[3:5]==b[3:5][::-1] and a[3]!=b[3] and a[5]==b[5]>0
assert a[5]==1 and sorted((a[3],b[3]))==[0,1]
print('PASS: same exact single, pair and richness margins; conditional ABC and ABD triple completion exchange 0 and 1')
