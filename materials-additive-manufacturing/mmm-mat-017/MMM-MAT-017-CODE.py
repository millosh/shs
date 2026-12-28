"""Synthetic dimensional model y=s*x+b; no printer measured."""
from fractions import Fraction as F
from itertools import product
import json
MODELS=list(product([F(i,100) for i in range(96,105,2)],[F(i,10) for i in range(-2,3)]))
EPS=F(1,50)
def pred(m,x):return m[0]*x+m[1]
def feasible(readings):
 return [m for m in MODELS if all(abs(pred(m,x)-y)<=EPS for x,y in readings)]
def width(models,x):
 v=[pred(m,x) for m in models];return max(v)-min(v)
def run():
 rows=[]
 for truth in MODELS:
  for e1,e2 in product((-EPS,F(0),EPS),repeat=2):
   r1=(10,pred(truth,10)+e1);r2=(5,pred(truth,5)+e2)
   f1=feasible([r1]);f2=feasible([r1,r2])
   rows.append((len(f1),len(f2),width(f1,2),width(f2,2),truth in f2))
 return {'fixtures':len(rows),'model_count':len(MODELS),'single_ambiguous':sum(a>1 for a,b,c,d,e in rows),'two_ambiguous':sum(b>1 for a,b,c,d,e in rows),'strictly_narrower':sum(d<c for a,b,c,d,e in rows),'all_true_models_retained':all(e for a,b,c,d,e in rows),'max_single_width_mm':str(max(c for a,b,c,d,e in rows)),'max_two_width_mm':str(max(d for a,b,c,d,e in rows)),'single_width_gt_0p10':sum(c>F(1,10) for a,b,c,d,e in rows),'two_width_gt_0p10':sum(d>F(1,10) for a,b,c,d,e in rows)}
if __name__=='__main__':print(json.dumps(run(),indent=2,sort_keys=True))
