from fractions import Fraction as F
import json
x=[('NOUN-amod-ADJ',8276,93),('NOUN-det-DET',1659,98),('ADJ-nsubj-NOUN',672,91),('VERB-nsubj-PROPN',655,56)]
def bounds(c,p):
 a=F(2*p-1,200);b=F(2*p+1,200)
 lo=c//b+1;hi=c//a
 return lo,hi
rows={k:{'agree':c,'printed_percent':p,'denominator_range':bounds(c,p)} for k,c,p in x}
n=sum(c for _,c,_ in x);lo=sum(v['denominator_range'][0] for v in rows.values());hi=sum(v['denominator_range'][1] for v in rows.values())
print(json.dumps({'rows':rows,'pooled_agreement_range':[str(F(n,hi)),str(F(n,lo))],'macro_agreement_range':[str(sum(F(v['agree'],v['denominator_range'][1]) for v in rows.values())/4),str(sum(F(v['agree'],v['denominator_range'][0]) for v in rows.values())/4)]},indent=2))
