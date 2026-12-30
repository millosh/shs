import json
from fractions import Fraction as F
# aggregate factual annotation counts from UD Serbian SET VerbForm page; columns Fin Inf Part Conv
M={'VERB':[4419,642,3352,0],'AUX':[5750,149,304,0],'ADJ':[0,0,1094,0],'ADV':[0,0,1,281]}
total=[sum(v[i] for v in M.values()) for i in range(4)]
va=[M['VERB'][i]+M['AUX'][i] for i in range(4)]
print(json.dumps({'all_by_label':dict(zip(['Fin','Inf','Part','Conv'],total)),'all_tokens':sum(total),'VERB_AUX_tokens':sum(va),'excluded_by_VERB_AUX':sum(total)-sum(va),'excluded_labels':dict(zip(['Fin','Inf','Part','Conv'],[t-v for t,v in zip(total,va)])),'excluded_participial_fraction':str(F(total[2]-va[2],total[2])),'excluded_all_fraction':str(F(sum(total)-sum(va),sum(total)))},sort_keys=True,indent=2))
