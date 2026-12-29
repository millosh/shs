import itertools as it,collections as co,json
from fractions import Fraction as F
def main():
 g=co.defaultdict(dict)
 for pos in it.combinations(range(1,9),3):
  wins=15-sum(r-i for i,r in enumerate(pos,1))
  ap=sum(F(i,r) for i,r in enumerate(pos,1))/3
  g[wins][ap]=pos
 gap=max(max(v)-min(v) for v in g.values());k=next(k for k,v in sorted(g.items()) if max(v)-min(v)==gap);v=g[k]
 return dict(total=56,auc_classes=len(g),ambiguous=sum(len(v)>1 for v in g.values()),max_ap_gap=str(gap),witness=dict(auc=str(F(k,15)),low_ranks=v[min(v)],high_ranks=v[max(v)],low_ap=str(min(v)),high_ap=str(max(v))),classes=[dict(wins=k,ap=sorted(map(str,v))) for k,v in sorted(g.items())])
if __name__=='__main__':print(json.dumps(main(),indent=2))
