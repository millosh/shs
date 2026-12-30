from fractions import Fraction as F
import json
def run():
 N,third,sing=371,281,292
 a=[]
 for x in range(max(0,third+sing-N),min(third,sing)+1):
  d=F(x,third)-F(sing-x,N-third)
  a.append((x,d))
 return dict(total=N,third=third,singular=sing,intersection=[a[0][0],a[-1][0]],difference_bounds=[str(a[0][1]),str(a[-1][1])],difference_pp=[float(100*a[0][1]),float(100*a[-1][1])],positive_cases=sum(d>0 for x,d in a),negative_cases=sum(d<0 for x,d in a),ties=sum(d==0 for x,d in a),min_positive=min(x for x,d in a if d>0))
if __name__=='__main__':print(json.dumps(run(),indent=2))
