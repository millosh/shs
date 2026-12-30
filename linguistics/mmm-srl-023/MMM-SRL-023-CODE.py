from fractions import Fraction as F
from collections import Counter
import json
# non-empty exact feature-value sets, not inferred functional labels
rows={'DET':{'Dem':1132,'Ind':205,'Int,Rel':1271,'Neg':8,'Prs':719,'Tot':237},'PRON':{'Ind':26,'Int,Rel':207,'Neg':34,'Prs':2133,'Tot':5},'ADV':{'Dem':217,'Ind':32,'Int,Rel':274,'Neg':24,'Tot':62}}
def run():
 tot=Counter()
 for a in rows.values():tot.update(a)
 n=sum(tot.values());multi=tot['Int,Rel'];inc=Counter()
 for k,v in tot.items():
  for label in k.split(','):inc[label]+=v
 ni=sum(inc.values())
 return {'exact_set_counts':dict(sorted(tot.items())),'token_denominator':n,'incidence_counts':dict(sorted(inc.items())),'incidence_denominator':ni,'combined_token_share':str(F(multi,n)),'combined_incidence_share':str(F(2*multi,ni)),'personal_token_share':str(F(tot['Prs'],n)),'personal_incidence_share':str(F(inc['Prs'],ni)),'forced_split_Int_range':[0,multi],'forced_split_Rel_range':[0,multi]}
if __name__=='__main__':print(json.dumps(run(),indent=2))
