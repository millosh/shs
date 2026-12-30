import itertools,json
from collections import Counter
from fractions import Fraction as F
def partitions(s):
    if not s:yield ();return
    a=min(s)
    for pair in itertools.combinations(sorted(s-{a}),2):
        q=(a,*pair)
        for tail in partitions(s-set(q)):yield (q,)+tail
h=Counter();examples={}
for ps in partitions(set(range(9))):
    # grand mean 4, nine observations, 3 per replicate
    b=sum(F((sum(p)-12)**2,3) for p in ps);w=sum((x-F(sum(p),3))**2 for p in ps for x in p)
    assert b+w==60
    h[str(b)]+=1;examples.setdefault(str(b),ps)
print(json.dumps({'partitions':sum(h.values()),'total_ss':60,'between_ss_bounds':[str(min(map(F,h))),str(max(map(F,h)))],'between_fraction_bounds':[str(min(map(F,h))/60),str(max(map(F,h))/60)],'between_ss_histogram':dict(sorted(h.items(),key=lambda x:F(x[0]))),'endpoint_partitions':[examples[str(min(map(F,h)))],examples[str(max(map(F,h)))]]},indent=2))
