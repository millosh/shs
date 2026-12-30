from fractions import Fraction as F
from math import ceil,floor
import json
rows={'2011':([555467,638091,476642,454127,197506,166053],'2.88'),'2022':([773945,711946,459926,375565,156050,111912],'2.55')}
def run():
 out={};bounds={}
 for year,(counts,mean) in rows.items():
  n=sum(counts);base=sum(i*c for i,c in enumerate(counts[:-1],1));q=F(mean);e=F(1,200)
  lo=max(ceil(n*(q-e)),base+6*counts[-1]);hi=floor(n*(q+e))
  # Conservative closed rounding interval; no ties in these inputs.
  assert lo<=hi
  b=F(lo-base,counts[-1]),F(hi-base,counts[-1]);bounds[year]=b
  out[year]={'households':n,'base_members':base,'tail_households':counts[-1],'total_members_bounds':[lo,hi],'tail_mean_bounds':[str(x) for x in b],'tail_mean_decimal':[float(x) for x in b]}
 a,b=bounds['2011'],bounds['2022'];d=b[0]-a[1],b[1]-a[0]
 out['difference_2022_minus_2011']={'exact':[str(x) for x in d],'decimal':[float(x) for x in d],'both_signs_possible':d[0]<0<d[1]}
 return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
