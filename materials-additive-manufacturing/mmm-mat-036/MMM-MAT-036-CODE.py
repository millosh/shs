from fractions import Fraction as F
from itertools import product
from collections import Counter
import json
def seq(x):return round(F(3,4)*round(F(2,3)*x))
def direct(x):return round(F(1,2)*x)
def run():
 rows=[]
 for x,w in product(range(64),range(1,9)):
  a=seq(x+w)-seq(x);b=direct(x+w)-direct(x)
  rows.append(dict(x=x,w=w,sequential=a,direct=b,delta=a-b))
 h=Counter(r['delta'] for r in rows)
 return dict(n=len(rows),stage_factors=['2/3','3/4'],combined='1/2',delta_histogram=dict(sorted(h.items())),different=sum(r['delta']!=0 for r in rows),seq_collapsed_direct_nonzero=sum(r['sequential']==0<r['direct'] for r in rows),direct_collapsed_seq_nonzero=sum(r['direct']==0<r['sequential'] for r in rows),witness_seq_collapse=next(r for r in rows if r['sequential']==0<r['direct']),witness_direct_collapse=next(r for r in rows if r['direct']==0<r['sequential']),rows=rows)
if __name__=='__main__':print(json.dumps(run(),indent=2))
