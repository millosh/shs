from itertools import combinations_with_replacement
from collections import Counter
from fractions import Fraction as F
import json
def bh(p,q=F(1,20)):
 return max([0]+[i for i,v in enumerate(sorted(p),1) if v<=q*i/len(p)])
def run():
 grid=[F(i,1000) for i in (5,10,15,20,30,40,50,100,500,1000)]
 rows=[]
 for vals in combinations_with_replacement(grid,4):
  a=bh(vals);b=bh(vals+(F(1),))
  rows.append(dict(p=list(map(str,vals)),before=a,after=b,lost=a-b))
 c=Counter(r['lost'] for r in rows)
 return dict(grid=list(map(str,grid)),n=len(rows),loss_histogram=dict(sorted(c.items())),changed=sum(r['lost']>0 for r in rows),max_loss=max(c),witness=max(rows,key=lambda r:r['lost']),rows=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))
