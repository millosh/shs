import itertools,math,json
from fractions import Fraction as F
rows=[]
for m in itertools.combinations_with_replacement(range(1,10),4):
 if sum(m)!=12:continue
 p=F(math.prod(m),math.comb(12,4))
 rows.append({'workshop_item_counts':m,'uniform_four_item_all_workshops':str(p),'one_per_workshop_all_workshops':'1'})
print(json.dumps(rows,indent=2))
