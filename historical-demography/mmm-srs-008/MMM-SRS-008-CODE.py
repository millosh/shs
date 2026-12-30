"""Source: SORS 2023 census book, Table A2 (printed p.24), 2011/2022."""
from fractions import Fraction as F
import json
def compute():
 n0,i0,l0=6508453,127463,6380990
 n1,i1,l1=6014873,37956,5976917
 assert i0+l0==n0 and i1+l1==n1
 r0,r1=F(i0,n0),F(i1,n1)
 size=F(n1-n0)*(r0+r1)/2
 rate=F(n0+n1,2)*(r1-r0)
 assert size+rate==i1-i0
 def out(x):return {'exact':str(x),'decimal':round(float(x),6)}
 return {'years':{'2011':{'total':n0,'illiterate':i0,'literate':l0,'rate_percent':out(100*r0)},'2022':{'total':n1,'illiterate':i1,'literate':l1,'rate_percent':out(100*r1)}},'count_change':i1-i0,'rate_pp_change':out(100*(r1-r0)),'symmetric_size_component':out(size),'symmetric_rate_component':out(rate),'size_share_percent_of_count_decline':out(100*size/(i1-i0)),'rate_share_percent_of_count_decline':out(100*rate/(i1-i0))}
if __name__=='__main__':print(json.dumps(compute(),indent=2,sort_keys=True))
