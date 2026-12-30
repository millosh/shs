from fractions import Fraction as F
import json,itertools
# 2022 census population age 2+, public aggregate
rows=[('Belgrade',1648978,68280,45767),('Vojvodina',1707502,107094,21532),('Sumadija-West',1787518,93785,24482),('South-East',1382709,87245,17562)]
r={n:(F(d,t),F(u,t)) for n,t,d,u in rows}
pairs=[]
for a,b in itertools.combinations(r,2):
 p,q=r[a];v,w=r[b];lo=p-v-w;hi=p+q-v
 cross=(v-p)/(q-w) if q!=w else None
 pairs.append({'pair':[a,b],'independent_difference_bounds':[str(lo),str(hi)],'common_unknown_rate_crossing':str(cross) if cross is not None and 0<=cross<=1 else None,'independent_sign_ambiguous':lo<0<hi})
print(json.dumps({'rows':rows,'pairs':pairs,'total':sum(t for n,t,d,u in rows),'total_reported':sum(d for n,t,d,u in rows),'total_unknown':sum(u for n,t,d,u in rows)},indent=2))
