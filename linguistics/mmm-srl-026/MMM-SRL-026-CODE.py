from fractions import Fraction as F
import json
# UD SET Voice documentation snapshot (POS, Act, Pass, Empty)
rows=[('VERB',3352,0,5061),('ADJ',0,1094,10567),('AUX',304,0,5899)]
a=sum(r[1] for r in rows);p=sum(r[2] for r in rows);e=sum(r[3] for r in rows)
# inclusion of k passive-tagged adjective tokens, active-tagged fixed.
q={str(t):next(k for k in range(p+1) if F(k,a+k)>=t) for t in (F(1,10),F(1,5))}
print(json.dumps({'rows':rows,'tagged':a+p,'total_three_pos':a+p+e,'pass_tagged_share':str(F(p,a+p)),'pass_three_pos_share':str(F(p,a+p+e)),'verb_aux_pass_tagged_share':'0','minimal_included_adjective_pass_for_threshold':q},indent=2))
