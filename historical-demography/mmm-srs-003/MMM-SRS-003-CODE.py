"""Public regional census aggregate decomposition, no microdata."""
from fractions import Fraction as F
import json
DATA={'Belgrade':(1659440,1681405),'Vojvodina':(1931809,1740230),'Sumadija and Western Serbia':(2031697,1819318),'Southern and Eastern Serbia':(1563916,1406050)}
def solve():
 a=sum(x for x,y in DATA.values());b=sum(y for x,y in DATA.values())
 rows={k:{'2011':x,'2022':y,'change':y-x,'rate':str(F(y-x,x)),'share_change':str(F(y,b)-F(x,a))} for k,(x,y) in DATA.items()}
 gain=sum(max(0,y-x) for x,y in DATA.values());loss=sum(max(0,x-y) for x,y in DATA.values())
 return dict(total2011=a,total2022=b,net=b-a,gains=gain,losses=loss,gross_absolute=gain+loss,share_total_variation=str(sum(abs(F(y,b)-F(x,a)) for x,y in DATA.values())/2),regions=rows)
if __name__=='__main__':print(json.dumps(solve(),indent=2))
