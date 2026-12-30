"""Public aggregate reporting consistency audit, no individual or therapeutic data."""
from fractions import Fraction as F
import json
def solve():
    total=113;age=[7,21,64,21,0];reported=[30,81];pct10=[274,726]
    def compatible(n,p,d):return F(2*p-1,2)<=F(1000*n,d)<F(2*p+1,2)
    den=[[d for d in range(n,total+1) if compatible(n,p,d)] for n,p in zip(reported,pct10)]
    possible=[(a,total-a) for a in range(total+1) if compatible(a,pct10[0],total) and compatible(total-a,pct10[1],total)]
    return {'reported_total':total,'age_bins':age,'age_sum':sum(age),'category_counts':reported,'category_count_sum':sum(reported),'unaccounted_count':total-sum(reported),'reported_percent_tenths':pct10,'possible_denominators_by_count':den,'common_denominators':sorted(set(den[0])&set(den[1])),'compatible_binary_counts_if_total_113':possible,'percent_from_111':[str(F(100*n,111)) for n in reported],'percent_from_113':[str(F(100*n,113)) for n in reported]}
if __name__=='__main__':print(json.dumps(solve(),sort_keys=True,indent=2))
