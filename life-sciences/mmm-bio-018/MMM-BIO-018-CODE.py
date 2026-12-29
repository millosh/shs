import itertools as it,collections as co,json
from fractions import Fraction as F
def sign(x):return (x>0)-(x<0)
def main():
 symbols=list(it.product(range(1,5),repeat=2));counts=co.Counter();witness=None
 for pairs in it.combinations_with_replacement(symbols,4):
  a=sum(p[0] for p in pairs);b=sum(p[1] for p in pairs);m=sum(F(y,x) for x,y in pairs)/4
  k=sign(m-1), sign(b-a);counts[k]+=1
  if witness is None and k[0]*k[1]==-1:witness=dict(pairs=pairs,unit_mean=str(m),pooled_ratio=str(F(b,a)))
 return dict(total=sum(counts.values()),sign_table={str(k):v for k,v in sorted(counts.items())},strict_reversal=sum(v for k,v in counts.items() if k[0]*k[1]==-1),witness=witness)
if __name__=='__main__':print(json.dumps(main(),indent=2))
