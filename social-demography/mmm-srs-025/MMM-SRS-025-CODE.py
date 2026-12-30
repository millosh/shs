from fractions import Fraction as F
from itertools import product
import json
M=(1004774,1444770,135397,147906);W=(760629,1459632,526021,199173);UM,UW=6892,6357;NM,NW=sum(M)+UM,sum(W)+UW
def run():
 d=[F(m,NM)-F(w,NW) for m,w in zip(M,W)]
 intervals=[(x-F(UW,NW),x+F(UM,NM)) for x in d]
 assert all(a>0 or b<0 for a,b in intervals)
 positive=[i for i,x in enumerate(d) if x>0]
 base=sum(d[i] for i in positive);lo=base-F(UW,NW);hi=base+F(UM,NM)
 return dict(denominators=[NM,NW],known_counts=[M,W],unknown_counts=[UM,UW],positive_indices=positive,sign_intervals=[[str(a),str(b)] for a,b in intervals],tv_bounds=[str(lo),str(hi)],tv_pp=[float(100*lo),float(100*hi)])
if __name__=='__main__':print(json.dumps(run(),indent=2))
