from itertools import product
from fractions import Fraction as F
from collections import Counter
import json
def run():
 rows=[];g=F(4,5);c=F(3,5)
 for a,b in product(range(1,10),repeat=2):
  lo=max(a,b);hi=min(10,a+b)
  low=g*F(lo,10);high=g*F(hi,10);ind=g*(1-(1-F(a,10))*(1-F(b,10)))
  relation='always_above' if low>c else 'always_below' if high<c else 'strictly_both' if low<c<high else 'touches'
  rows.append(dict(marginals_tenths=(a,b),low=str(low),high=str(high),independent=str(ind),relation=relation,independent_above=ind>c))
 return dict(gate=str(g),comparator=str(c),n=len(rows),classes=dict(Counter(r['relation'] for r in rows)),independent_above_but_not_robust=sum(r['independent_above'] and r['relation']!='always_above' for r in rows),witness=next(r for r in rows if r['relation']=='strictly_both' and r['independent_above']),rows=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))
