from itertools import product
from fractions import Fraction as F
from collections import Counter
import json
x=range(4);rows=[]
for w in product(range(1,10),repeat=4):
 if sum(w)!=12 or sum(i*j for i,j in zip(x,w))!=18:continue
 unit=max(abs(F(18-i*j,12-j)-F(3,2)) for i,j in zip(x,w))
 row=max(abs(F(18-i,11)-F(3,2)) for i in x)
 rows.append((w,unit,row))
d=Counter(str(u) for _,u,_ in rows)
print(json.dumps({'weight_vectors':len(rows),'unit_deletion_range':[str(min(u for _,u,_ in rows)),str(max(u for _,u,_ in rows))],'row_deletion':str(rows[0][2]),'unit_histogram':dict(sorted(d.items())),'min_witness':next(w for w,u,_ in rows if u==min(t[1] for t in rows)),'max_witness':next(w for w,u,_ in rows if u==max(t[1] for t in rows))},indent=2))
