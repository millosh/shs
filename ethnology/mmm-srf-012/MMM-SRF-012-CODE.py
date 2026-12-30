from itertools import combinations
from fractions import Fraction as F
# Explicitly documented modes only: family, community-expert/peer, association as learning channel, formal school, event-based instruction.
ROWS={"Slava":{0},"Kolo":{1,3},"Gusle":{0,1,2,3},"Zlakusa":{1,3,4}}
def solve():
 u=set(range(5));out={}
 for a,b in combinations(ROWS,2):
  x,y=ROWS[a],ROWS[b];d=F(len(x&y),len(x|y))
  possible=[]
  for m in range(32):
   xx={i for i in u if m>>i&1}
   if not x<=xx:continue
   for n in range(32):
    yy={i for i in u if n>>i&1}
    if y<=yy:possible.append(F(len(xx&yy),len(xx|yy)))
  out[a+" / "+b]={"documented_jaccard":str(d),"unknown_completion_min":str(min(possible)),"unknown_completion_max":str(max(possible))}
 return {"documented_modes":{a:sorted(x) for a,x in ROWS.items()},"mode_counts":[sum(i in x for x in ROWS.values()) for i in range(5)],"pairwise":out}

if __name__=="__main__":
 import json
 print(json.dumps(solve(),sort_keys=True,indent=2))
