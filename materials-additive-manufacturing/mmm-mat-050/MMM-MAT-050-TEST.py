import json,collections
d=json.load(open('MMM-MAT-050-RESULTS.json')); c=collections.Counter()
for m in range(4096):
    if m.bit_count()!=6:continue
    b=lambda i:(m>>i)&1
    # intra-row cancels; compare only boundary pairs
    c[(b(3)!=b(4))+(b(7)!=b(8))-(b(3)!=b(7))-(b(4)!=b(8))]+=1
assert dict(c)=={int(k):v for k,v in d['difference_histogram'].items()}
assert sum(c.values())==924
print('PASS: 924 bitmask endpoint-difference checks')
