import itertools,json,math
from collections import Counter
# 2 outlets, 3 topics, six items per outlet, four per topic: labelled tables.
p=Counter();w={}
for a in itertools.product(range(5),repeat=3):
 if sum(a)!=6:continue
 b=tuple(4-i for i in a);v=math.prod(i**i for i in a+b if i)
 p[v]+=1;w.setdefault(v,[a,b])
def h(v):return math.log2(6)-math.log2(v)/12
print(json.dumps({'tables':sum(p.values()),'exact_product_histogram':dict(sorted(p.items())),'conditional_entropy_bits':[round(h(max(p)),12),round(h(min(p)),12)],'mutual_information_bits':[round(math.log2(3)-h(min(p)),12),round(math.log2(3)-h(max(p)),12)],'witnesses':[w[max(p)],w[min(p)]]},sort_keys=True,indent=2))
