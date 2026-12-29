"""Benign layer travel fixture with unit-norm virtual grid; not G-code."""
from itertools import product,combinations,permutations
from collections import Counter
import json
START=(0,0)
POINTS=list(product(range(2),range(3)))
SETS=list(combinations(POINTS,3))
def dist(a,b):return sum(abs(x-y) for x,y in zip(a,b))
def length(start,seq):return sum(dist(a,b) for a,b in zip((start,)+seq,seq))
def calculate():
    hist=Counter();witness=None;maxgap=0;best_hist=Counter()
    for A,B in product(SETS,repeat=2):
     pa=min(permutations(A),key=lambda p:(length(START,p),p));pb=min(permutations(B),key=lambda p:(length(pa[-1],p),p))
     greedy=length(START,pa)+length(pa[-1],pb)
     optimal,oa,ob=min((length(START,x)+length(x[-1],y),x,y) for x,y in product(permutations(A),permutations(B)))
     gap=greedy-optimal;hist[gap]+=1;best_hist[optimal]+=1
     if gap>maxgap:
      maxgap=gap;witness={'layers':[A,B],'greedy_path':[pa,pb],'optimal_path':[oa,ob],'greedy':greedy,'optimal':optimal}
    return {'fixtures':len(SETS)**2,'gap_histogram':dict(sorted(hist.items())),
      'optimum_histogram':dict(sorted(best_hist.items())),'strict_improvement':sum(v for k,v in hist.items() if k>0),
      'max_gap_grid_units':maxgap,'witness':witness}
if __name__=='__main__':print(json.dumps(calculate(),indent=2,sort_keys=True))
