"""Independent antichain enumeration of minimal accepted subsets."""
import json
from collections import Counter
j=json.load(open('MMM-MAIN-079-RESULTS.json'))
n=0;c=Counter();h=Counter()
for word in range(1<<16):
 ant=[i for i in range(16) if word&(1<<i)]
 if any(a!=b and a&b==a for a in ant for b in ant):continue
 n+=1
 accept={s for s in range(16) if any(s&a==a for a in ant)}
 if 0 in accept or not {7,11,13,14,15}<=accept:continue
 p=sum(s.bit_count()==2 for s in accept);q=sum(s.bit_count()==1 for s in accept)
 c[str(p)]+=1;h[str((p,q))]+=1
assert n==j['monotone_tables']==168
assert sum(c.values())==j['same_baseline_and_single_loss_pass']
assert {str(k):c[str(k)] for k in range(7)}==j['two_retained_success_histogram'] and h==j['joint_histogram']
for k,f in j['witnesses'].items():
 assert f[0]==0 and all(f[i]==1 for i in (7,11,13,14,15))
 assert sum(f[i] for i in range(16) if i.bit_count()==2)==int(k)
print('PASS: antichain count; full acceptance histogram; extreme witnesses')
