"""Exact finite partial-identification of anonymous bounded marker differences."""
from fractions import Fraction as F
import itertools as it,collections,json
def bounds(a,b):
    d=sum(a)-sum(b);return F(d-4,3),F(d+4,3)
def sign(x):return (x>0)-(x<0)
def run():
    counts=collections.Counter();cases=[]
    for a,b in it.product(it.product(range(5),repeat=2),repeat=2):
       obs=F(sum(a)-sum(b),2);l,h=bounds(a,b)
       # strict sign invariant across all completions
       k='positive' if l>0 else 'negative' if h<0 else 'zero_possible'
       counts[k]+=1
       if obs:
          counts['nonzero_observed']+=1
          if l<=0<=h:counts['nonzero_observed_zero_possible']+=1
          if (obs>0 and l<0) or (obs<0 and h>0):counts['nonzero_observed_strict_reversal_possible']+=1
       cases.append({'a':a,'b':b,'observed_difference':str(obs),'lower':str(l),'upper':str(h),'category':k})
    return {'cases':len(cases),'counts':dict(sorted(counts.items())),'examples':[x for x in cases if x['a'] in [(1,2),(4,4)] and x['b']==(0,1)]}
if __name__=='__main__':print(json.dumps(run(),indent=2))
