import itertools as it,collections as co,json
from fractions import Fraction as F
def main():
 g=co.defaultdict(dict)
 for a,b in it.product(range(1,9),repeat=2):
  se2=F(a+b,4);df=F(3*(a+b)**2,a*a+b*b)
  g[se2][df]=(a,b)
 gap=max(max(v)-min(v) for v in g.values());k=next(k for k,v in sorted(g.items()) if max(v)-min(v)==gap);v=g[k]
 return dict(total=64,se2_classes=len(g),ambiguous=sum(len(v)>1 for v in g.values()),max_df_gap=str(gap),witness=dict(se2=str(k),low_variances=v[min(v)],high_variances=v[max(v)],low_df=str(min(v)),high_df=str(max(v))),classes=[dict(se2=str(k),df=sorted(map(str,v))) for k,v in sorted(g.items())])
if __name__=='__main__':print(json.dumps(main(),indent=2))
