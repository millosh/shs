from fractions import Fraction as F
import json
# accusative, dative, genitive, instrumental, locative, nominative, vocative; case-tagged only
S=[[5125,608,8158,1085,2837,5995,2],[1619,97,58,34,34,563,0]]
P=[[2145,210,2272,829,882,2316,44],[1961,511,253,134,126,1153,2]]
def tv(a,b):return sum(abs(F(x,sum(a))-F(y,sum(b))) for x,y in zip(a,b))/2
def mix(a,b,w):return [w*F(x,sum(a))+(1-w)*F(y,sum(b)) for x,y in zip(a,b)]
def fmt(x):return {'exact':str(x),'decimal':float(x)}
n,p=tv(S[0],P[0]),tv(S[1],P[1]);pooled=tv([sum(x) for x in zip(*S)],[sum(x) for x in zip(*P)])
half=tv(mix(*S,F(1,2)),mix(*P,F(1,2)))
print(json.dumps({'case_tagged_totals':[[sum(x) for x in S],[sum(x) for x in P]],'noun_tv':fmt(n),'pron_tv':fmt(p),'pooled_tv':fmt(pooled),'equal_POS_weight_tv':fmt(half),'mean_conditional_tv':fmt((n+p)/2)},indent=2))
