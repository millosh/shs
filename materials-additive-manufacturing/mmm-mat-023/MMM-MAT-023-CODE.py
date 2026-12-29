import itertools,json,collections
from fractions import Fraction as F
ANGLES=[(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(4,5),F(3,5)),(F(5,13),F(12,13)),(F(12,13),F(5,13)),(F(119,169),F(120,169))]
def fits(w,h,W,H,m,c,s):return w*c+h*s+2*m<=W and w*s+h*c+2*m<=H
def study():
 counts=collections.Counter();by_margin=collections.defaultdict(collections.Counter)
 for w,h,W,H,m in itertools.product(range(1,7),range(1,7),range(2,8),range(2,8),(F(0),F(1,4))):
  if w<h:continue
  a=[fits(w,h,W,H,m,c,s) for c,s in ANGLES];k='orthogonal_fit' if any(a[:2]) else 'rotation_only_fit' if any(a) else 'no_tested_fit'
  counts[k]+=1;by_margin[str(m)][k]+=1
  if w*h<=(W-2*m)*(H-2*m) and not any(a):counts['area_pass_no_tested_fit']+=1
 return {'fixtures':sum(counts[k] for k in ('orthogonal_fit','rotation_only_fit','no_tested_fit')),'counts':dict(counts),'by_margin':{k:dict(v) for k,v in by_margin.items()},'witness':{'width_height':[6,1],'envelope':[5,5],'cos_sin':['119/169','120/169'],'rotated_bbox':['834/169','839/169'],'zero_margin_fit':fits(6,1,5,5,F(0),*ANGLES[-1]),'quarter_margin_fit':fits(6,1,5,5,F(1,4),*ANGLES[-1])}}
if __name__=='__main__':print(json.dumps(study(),indent=2,sort_keys=True))
