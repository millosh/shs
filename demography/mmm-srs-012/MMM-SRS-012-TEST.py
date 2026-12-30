import json,pathlib
result=json.loads(pathlib.Path("MMM-SRS-012-RESULTS.json").read_text())
from fractions import Fraction as F
from itertools import combinations
# Independent transcription: census total, continuous same-settlement since birth, within-country, abroad.
raw={"Belgrade":(1681405,814401,595563,271441),"Vojvodina":(1740230,923177,534226,282827),"Sumadija-West":(1819318,1020872,669276,129170),"South-East":(1406050,796454,524744,84852)}
assert result["totals"]==[6647003,3092099,2323809,768290]
for k,(n,s,d,a) in raw.items():
 assert n-s==d+a
 for metric,v in [("migrant/resident",F(n-s,n)),("abroad/resident",F(a,n)),("abroad/migrant",F(a,n-s))]:assert result["shares"][k][metric]==str(v)
for metric,rank in result["ranks"].items():
 def parts(k):
  n,s,d,a=raw[k];return {"migrant/resident":(n-s,n),"abroad/resident":(a,n),"abroad/migrant":(a,n-s)}[metric]
 for x,y in zip(rank,rank[1:]):
  i,j=parts(x);k,l=parts(y);assert i*l>k*j
for (a,ra),(b,rb) in combinations(result["ranks"].items(),2):
 assert result["reversals"].get(a+" vs "+b,result["reversals"].get(b+" vs "+a))==sum((ra.index(x)-ra.index(y))*(rb.index(x)-rb.index(y))<0 for x,y in combinations(raw,2))

print("PASS: distinct deterministic oracle agrees with all reported values")
