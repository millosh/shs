"""Benign decorative pixel masks, local vertical adjacency proxy only."""
import json
from collections import Counter
D=3
def connected(s):
 seen={min(s)}
 while 1:
    nxt=seen | {(x+dx,y+dy) for x,y in seen for dx,dy in ((1,0),(-1,0),(0,1),(0,-1)) if (x+dx,y+dy) in s}
    if nxt==seen:return len(seen)==len(s)
    seen=nxt
def rotate(s):return {(D-1-y,x) for x,y in s}
def risk(s):
 bottom=min(y for x,y in s)
 return sum(y>bottom and (x,y-1) not in s for x,y in s)
def calculate():
 hist=Counter();n=0;different=0;none=0;maxspread=0;example=None
 for mask in range(1,1<<(D*D)):
    s={(i%D,i//D) for i in range(D*D) if mask>>i&1}
    if not connected(s):continue
    vals=[];t=s
    for _ in range(4):
     vals.append(risk(t));t=rotate(t)
    n+=1;lo,hi=min(vals),max(vals);different+=lo!=hi;none+=lo==0;maxspread=max(maxspread,hi-lo)
    hist[(lo,hi)]+=1
    if hi-lo>=2 and example is None:example=dict(mask=mask,points=sorted(s),scores=vals)
 return dict(nonempty_masks=511,connected_masks=n,orientation_sensitive=different,at_least_one_zero_proxy=none,max_spread=maxspread,witness=example,histogram={f'{a},{b}':v for (a,b),v in sorted(hist.items())})
if __name__=='__main__':print(json.dumps(calculate(),indent=2,sort_keys=True))
