import json
from fractions import Fraction as F
r=json.load(open('MMM-SRL-018-RESULTS.json'));a=[]
for k,(c,p) in {'NOUN-amod-ADJ':(8276,93),'NOUN-det-DET':(1659,98),'ADJ-nsubj-NOUN':(672,91),'VERB-nsubj-PROPN':(655,56)}.items():
 ns=[i for i in range(c,2*c+1) if (200*c+i)//(2*i)==p]
 assert r['rows'][k]['denominator_range']==[min(ns),max(ns)]
 a.append((c,min(ns),max(ns)))
n=sum(x[0] for x in a)
assert r['pooled_agreement_range']==[str(F(n,sum(x[i] for x in a))) for i in (2,1)]
assert r['macro_agreement_range']==[str(sum(F(x[0],x[i]) for x in a)/4) for i in (2,1)]
print('PASS independent integer rounding enumeration and endpoint monotonicity')
