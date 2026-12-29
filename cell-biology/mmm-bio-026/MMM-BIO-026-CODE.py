from fractions import Fraction
from collections import defaultdict
import json
N=15; REF={0,1,3,4,5,6,8,9}
def count(s):
 s=set(s); n=0
 while s:
  todo=[s.pop()];n+=1
  while todo:
   i=todo.pop();r,c=divmod(i,5)
   for j in (i-5,i+5,i-1 if c else -1,i+1 if c<4 else -1):
    if j in s:s.remove(j);todo.append(j)
 return n
def run():
 g=defaultdict(dict)
 for b in range(1<<N):
  s={i for i in range(N) if b>>i&1}; q=Fraction(len(s&REF),len(s|REF)); c=count(s);g[q].setdefault(c,b)
 best=max(g,key=lambda q:(max(g[q])-min(g[q]),q))
 return {'masks':1<<N,'reference_components':count(REF),'iou_classes':len(g),'ambiguous_classes':sum(len(v)>1 for v in g.values()),'max_count_gap':max(max(v)-min(v) for v in g.values()),'witness_iou':str(best),'witness_masks':{str(c):g[best][c] for c in (min(g[best]),max(g[best]))}}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
