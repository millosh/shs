from fractions import Fraction as F
import importlib.util
from pathlib import Path
s=importlib.util.spec_from_file_location('q',Path(__file__).with_name('MMM-SRL-027-CODE.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
g=m.solve();N,D,S,P=m.N,m.D,m.S,m.P
# For all feasible outside-Pos definite/singular totals, extreme inside-Pos association:
# using indefinite counts I=P-d, max possible difference when all indefinite in nonsingular;
# min when all indefinite in singular. For given I, monotonic in respective denominator.
amin=-(N-D)/(S-(N-P));amax=(N-D)/(P-S)
a=F(-(N-D),S-(N-P));b=F(N-D,P-S)
assert F(g['conditional_difference_min'])==a and F(g['conditional_difference_max'])==b
for w,v in [(g['min_witness_d_s_j'],a),(g['max_witness_d_s_j'],b)]:
    d,s,j=w;inside=[j,d-j,s-j,P-d-s+j]
    od,os=D-d,S-s;outside_joint=max(0,od+os-(N-P))
    outside=[outside_joint,od-outside_joint,os-outside_joint,N-P-od-os+outside_joint]
    assert min(inside+outside)>=0 and sum(inside)==P and sum(outside)==N-P
    assert inside[0]+inside[1]+outside[0]+outside[1]==D and inside[0]+inside[2]+outside[0]+outside[2]==S
    assert F(j,s)-F(d-j,P-s)==v
# Analytic count of feasible j for each d,s; d+s>P and d>s throughout.
# width is s-(d+s-P)+1=P-d+1, independent of s.
assert D-(N-P)+S-(N-P)>P and D-(N-P)>S
assert g['projected_feasible_triples']==(N-P+1)*sum(P-d+1 for d in range(D-(N-P),D+1))
print('PASS: sharp analytic risk-difference extremes, explicit 8-cell witnesses, and independent projected triple count.')
