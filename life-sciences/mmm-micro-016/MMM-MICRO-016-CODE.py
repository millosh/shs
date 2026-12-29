import itertools as it,collections as co,json
from fractions import Fraction as F
def main():
 groups=co.defaultdict(dict)
 for a in it.combinations_with_replacement(range(1,17),5):
  if sum(a)!=20:continue
  s=sum(x*x for x in a)
  e=sum(4*x*(20-x)**3 for x in a)
  groups[s][e]=a
 gap=max(max(g)-min(g) for g in groups.values());k=next(k for k,g in sorted(groups.items()) if max(g)-min(g)==gap);v=groups[k]
 # count all distinct multisets, not distinct target values
 n=sum(1 for a in it.combinations_with_replacement(range(1,17),5) if sum(a)==20)
 return dict(total_profiles=n,summary_classes=len(groups),ambiguous=sum(len(g)>1 for g in groups.values()),denominator=20**4,max_gap_numerator=gap,max_gap=str(F(gap,20**4)),witness=dict(sum_squares=k,low_profile=v[min(v)],high_profile=v[max(v)],low_expected=str(F(min(v),20**4)),high_expected=str(F(max(v),20**4))),classes=[dict(sum_squares=k,expected_numerators=sorted(g)) for k,g in sorted(groups.items())])
if __name__=='__main__':print(json.dumps(main(),indent=2))
