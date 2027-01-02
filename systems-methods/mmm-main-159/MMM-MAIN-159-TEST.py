import itertools,collections,json,subprocess,sys
d=json.loads(subprocess.check_output([sys.executable,'MMM-MAIN-159-CODE.py']))
# Enumerate five rows of three-bit words, selecting exact column margins.
h=collections.Counter()
for rows in itertools.product(range(8),repeat=5):
 if any(sum((r>>j)&1 for r in rows)!=3 for j in range(3)):continue
 k=(sum(r.bit_count()>=2 for r in rows),rows.count(7));h[k]+=1
assert sum(h.values())==1000
assert h=={(p['two_or_more'],p['all_three']):p['count'] for p in d['histogram']}
for p in d['histogram']:
 w=p['witness'];assert all(len(set(a))==3 for a in w);assert sum(sum(i in a for a in w)>=2 for i in range(5))==p['two_or_more'];assert len(set.intersection(*map(set,w)))==p['all_three']
print('PASS: 32768 row-word matrices inspected, 1000 eligible; exact count and witness agreement')
