from fractions import Fraction as F
import json
A=(3231978-492239,3415025-463213)
L=(1507504,1297017)
H=(73485,385859)
def run():
 base=F(L[0],A[0])-F(L[1],A[1])
 full=F(L[0]+H[0],A[0])-F(L[1]+H[1],A[1])
 slope=F(H[1],A[1])-F(H[0],A[0])
 critical=base/slope
 # Female count needed if male count fixed or all male unpaid household group included.
 need=[(F((L[0]+h)*A[1],A[0])-L[1]) for h in (0,H[0])]
 return dict(adult_denominators=A,active=L,unpaid_housework=H,baseline_gap=str(base),all_inclusion_gap=str(full),equal_fraction_break_even=str(critical),female_minimum_to_match=[-(-x.numerator//x.denominator) for x in need],gap_percent_points=[float(base*100),float(full*100)],critical_fraction=float(critical))
if __name__=='__main__':print(json.dumps(run(),indent=2))
