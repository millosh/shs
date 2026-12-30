from math import comb
from fractions import Fraction as F
import json
N,K,m=825,80,83
def q(n):return 1-F(comb(N-n,m),comb(N,m))
a=q(N-K+1)+(K-1)*q(1);b=25*q(11)+55*q(10)
assert all(q(n+1)-q(n)<=q(n)-q(n-1) for n in range(1,N-K+1))
print(json.dumps({'hypothetical_N':N,'families':K,'draw':m,'minimum_expected':float(a),'maximum_expected':float(b),'observed_family_count':41,'inside_expected_range':a<=41<=b},indent=2))
