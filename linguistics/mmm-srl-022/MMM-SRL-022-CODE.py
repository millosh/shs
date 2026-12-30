from fractions import Fraction as F
import json
rows=[('SET',7534,5880,'3.37801964427927'),('ParCoLab',2549,2040,'3.0066692820714')]
def run():
 out={}
 for name,n,l,m in rows:
  r=n-l;v=F(m);eps=F(1,2*10**len(m.split('.')[1]));lo=n*(v-eps);hi=n*(v+eps)
  t=round(n*v);assert lo<=t<=hi and hi-lo<1
  diff=lambda a:F(a,l)-F(t-a,r)
  out[name]={'n':n,'left':l,'right':r,'total_distance':t,'left_subtotal_bounds':[l,t-r],'left_minus_right_bounds':[str(diff(l)),str(diff(t-r))],'tie_subtotal':str(F(l*t,n)),'strict_sign_reversal_possible':diff(l)<0<diff(t-r)}
 return out
if __name__=='__main__':print(json.dumps(run(),indent=2))
