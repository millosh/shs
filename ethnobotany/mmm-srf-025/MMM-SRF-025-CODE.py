from fractions import Fraction as F
import json
def run():
 N,K=392,66;q,r=divmod(N,K)
 low=(K-r)*q*q+r*(q+1)**2;high=(N-K+1)**2+K-1
 return dict(informants=N,localities=K,balanced_counts={q:K-r,q+1:r},concentrated_counts={1:K-1,N-K+1:1},sum_squares_bounds=[low,high],effective_locality_bounds=[str(F(N*N,high)),str(F(N*N,low))],decimal=[float(F(N*N,high)),float(F(N*N,low))])
if __name__=='__main__':print(json.dumps(run(),indent=2))
