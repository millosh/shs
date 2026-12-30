from fractions import Fraction as F
from itertools import combinations
# SORS Table 1: total, migrant subtotal, from Serbian settlements, from abroad.
ROWS={"Belgrade":(1681405,867004,595563,271441),"Vojvodina":(1740230,817053,534226,282827),"Sumadija-West":(1819318,798446,669276,129170),"South-East":(1406050,609596,524744,84852)}
def solve():
 totals=[sum(r[i] for r in ROWS.values()) for i in range(4)]
 scores={k:{"migrant/resident":F(m,n),"abroad/resident":F(a,n),"abroad/migrant":F(a,m)} for k,(n,m,d,a) in ROWS.items()}
 ranks={metric:sorted(ROWS,key=lambda x:scores[x][metric],reverse=True) for metric in next(iter(scores.values()))}
 return {"totals":totals,"shares":{k:{m:str(v) for m,v in d.items()} for k,d in scores.items()},"ranks":ranks,"reversals":{a+" vs "+b:sum((ra.index(x)<ra.index(y))!=(rb.index(x)<rb.index(y)) for x,y in combinations(ROWS,2)) for (a,ra),(b,rb) in combinations(ranks.items(),2)}}

if __name__=="__main__":
 import json
 print(json.dumps(solve(),sort_keys=True,indent=2))
