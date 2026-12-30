from fractions import Fraction as F
def solve():
 a,b=69,83;rows=[]
 for cap in (83,100,125,150,152,200,None):
  lo=max(0,a+b-cap) if cap is not None else 0
  hi=min(a,b)
  rows.append({"hypothetical_cap":cap,"overlap_min":lo,"overlap_max":hi,"jaccard_min":str(F(lo,a+b-lo)),"jaccard_max":str(F(hi,a+b-hi))})
 return {"reported_species_counts":[a,b],"bounds":rows}

if __name__=="__main__":
 import json
 print(json.dumps(solve(),sort_keys=True,indent=2))
