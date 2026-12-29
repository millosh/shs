from itertools import combinations,product
from fractions import Fraction as F
import json
from collections import Counter
def run():
 w=(1,1,2,4); pairs=list(combinations(range(4),2)); den=sum(w[i]*w[j] for i,j in pairs)
 probs=[F(w[i]*w[j],den) for i,j in pairs]
 pi=[sum(p for s,p in zip(pairs,probs) if i in s) for i in range(4)]
 rows=[]
 for y in product(range(4),repeat=4):
  t=sum(y);vals=[]
  for s in pairs:
   ht=sum(F(y[i],pi[i]) for i in s)
   ratio=4*ht/sum(1/pi[i] for i in s)
   vals.append((2*sum(y[i] for i in s),ht,ratio))
  means=[sum(p*v[k] for p,v in zip(probs,vals)) for k in range(3)]
  mse=[sum(p*(v[k]-t)**2 for p,v in zip(probs,vals)) for k in range(3)]
  rows.append(dict(y=y,total=t,bias=[str(v-t) for v in means],mse=list(map(str,mse))))
 counts=Counter('ratio' if F(r['mse'][2])<F(r['mse'][1]) else 'HT' if F(r['mse'][2])>F(r['mse'][1]) else 'tie' for r in rows)
 return dict(weights=w,pairs=pairs,probabilities=list(map(str,probs)),inclusion=list(map(str,pi)),n=len(rows),naive_biased=sum(F(r['bias'][0])!=0 for r in rows),ht_biased=sum(F(r['bias'][1])!=0 for r in rows),ratio_biased=sum(F(r['bias'][2])!=0 for r in rows),mse_winner=dict(counts),max_abs_ratio_bias=max(rows,key=lambda r:abs(F(r['bias'][2]))),witness_ht_better=next(r for r in rows if F(r['mse'][1])<F(r['mse'][2])),witness_ratio_better=next(r for r in rows if F(r['mse'][2])<F(r['mse'][1])),rows=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))
