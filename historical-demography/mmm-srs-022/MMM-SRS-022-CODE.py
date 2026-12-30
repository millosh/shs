from fractions import Fraction as F
import json
# Each tuple: total, male census population, age 0–4 and 65–69
data={'Belgrade':[(83972,43537),(111874,48769)],'Vojvodina':[(84001,43283),(131507,59988)]}
def profile(d):
 n=sum(x[0] for x in d)
 w=[F(t,n) for t,m in d];p=[F(t-m,t) for t,m in d]
 return w,p,sum(a*b for a,b in zip(w,p))
def run():
 wa,pa,a=profile(data['Belgrade']);wb,pb,b=profile(data['Vojvodina'])
 within=sum((x+y)*(p-q)/2 for x,y,p,q in zip(wa,wb,pa,pb))
 mix=sum((x-y)*(p+q)/2 for x,y,p,q in zip(wa,wb,pa,pb))
 assert a-b==within+mix
 return {k:{'exact':str(v),'percentage_points':float(v*100)} for k,v in {'Belgrade_share':a,'Vojvodina_share':b,'difference':a-b,'within':within,'mix':mix,'age_0_4_difference':pa[0]-pb[0],'age_65_69_difference':pa[1]-pb[1]}.items()}
if __name__=='__main__':print(json.dumps(run(),indent=2))
