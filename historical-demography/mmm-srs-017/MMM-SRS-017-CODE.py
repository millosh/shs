import json
from fractions import Fraction as F
p,n=45758,968;N=1317;out={}
for P in (54454,54544):
 a=F(p,n);b=F(P,N)
 # symmetric product decomposition; category count * mean residents
 count=(N-n)*(a+b)/2;mean=(b-a)*(n+N)/2
 out[P]={'population_change':P-p,'mean_old':str(a),'mean_new':str(b),'mean_change':str(b-a),'count_component':str(count),'mean_component':str(mean),'component_sum':str(count+mean)}
print(json.dumps({'settlement_count_change':N-n,'interpretations_of_2022_total':out},sort_keys=True,indent=2))
