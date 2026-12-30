from fractions import Fraction as F
import json
rows=[('Slava',2014,1),('Kolo',2017,1),('Gusle',2018,1),('Zlakusa',2020,1),('Sljivovica',2022,1),('Kovacica',2024,1),('Pirot',2026,1),('Transhumance',2026,16)]
full=len(rows);sole=sum(n==1 for _,_,n in rows);prior=sum(y<2026 for _,y,_ in rows)
print(json.dumps({'country_profile_count':full,'sole_state_entries':sole,'prior_2026':prior,'new_2026':full-prior,'fractional_participation_accounting':str(sum(F(1,n) for _,_,n in rows)),'government_reported_dec_2':6,'difference_to_profile':full-6,'difference_to_sole':sole-6},sort_keys=True,indent=2))
