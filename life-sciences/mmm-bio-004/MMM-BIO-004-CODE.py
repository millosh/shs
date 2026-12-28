"""Anonymous stationary binary-state model; not a fitted biological model."""
from fractions import Fraction as F
import json
def statistics(p,n):
    rho=1-2*p
    # Var(n^-1 sum X_i) = [n Var X + 2 sum_{k=1}^{n-1}(n-k)Cov(X_1,X_{1+k})]/n^2.
    variance=(n+2*sum((n-k)*rho**k for k in range(1,n)))/F(4*n*n)
    return rho,variance,F(1,4)/variance

def main():
    rows=[]
    for p in map(F,['1/10','1/4','1/2']):
        for n in [2,4,8]:
            rho,v,neff=statistics(p,n)
            rows.append({'p':str(p),'n':n,'stationary_occupancy':'1/2','lag1_correlation':str(rho),'variance_of_mean':str(v),'variance_equivalent_n':str(neff),'variance_decimal':round(float(v),8),'n_eff_decimal':round(float(neff),6)})
    return {'classification':'anonymous synthetic state sequence; not empirical','rows':rows}
if __name__=='__main__':print(json.dumps(main(),indent=2))
