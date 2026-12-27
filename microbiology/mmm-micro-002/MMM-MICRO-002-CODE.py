"""Synthetic anonymous compositional counts; exact rational arithmetic."""
from fractions import Fraction as F
import json
def close(x):return tuple(F(v,sum(x)) for v in x)
def row(a,b):
 p,q=close(a),close(b)
 return {"absolute_fold":[str(F(y,x)) for x,y in zip(a,b)],"relative_fold":[str(y/x) for x,y in zip(p,q)],"A_to_B_fold":str(F(b[0],b[1])/F(a[0],a[1])),"baseline_fraction":[str(v) for v in p],"comparison_fraction":[str(v) for v in q]}
def result():
 a=(20,30,50)
 return {"third_feature_only":row(a,(20,30,150)),"common_doubling":row(a,(40,60,100)),"indistinguishable_scalings":[list((k*2,k*3,k*5)) for k in range(1,11)],"fixed_relative_fold_total_ratio_intervals":{"relative_fold_A":"1/2","total_ratio_needed_for_absolute_increase":">2","examples":[{"total_ratio":str(t),"absolute_A_fold":str(t/2)} for t in (F(1),F(2),F(3))]}}
if __name__=="__main__":print(json.dumps(result(),indent=2,sort_keys=True))
