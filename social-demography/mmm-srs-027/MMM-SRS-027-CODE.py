"""2022 Serbian family type data, Table 1, anonymous aggregate odds ratios."""
import json
from fractions import Fraction as F
# married without, consensual without, married with, consensual with
REG={'Belgrade':(107037,18154,206417,19371),'Vojvodina':(139057,19863,206424,25300),'Sumadija and Western Serbia':(159146,9334,240576,13479),'Southern and Eastern Serbia':(129485,10526,172011,18088)}
def metrics(v):
    a,b,c,d=v
    return dict(with_child_share=str(F(d,c+d)),without_child_share=str(F(b,a+b)),odds_ratio=str(F(d*a,b*c)),difference=str(F(d,c+d)-F(b,a+b)))
def calc():
    pooled=tuple(map(sum,zip(*REG.values())))
    mh=sum(F(a*d,sum(v)) for v in REG.values() for a,b,c,d in [v])/sum(F(b*c,sum(v)) for v in REG.values() for a,b,c,d in [v])
    return {'regional':{k:metrics(v) for k,v in REG.items()},'pooled_counts':pooled,'pooled':metrics(pooled),'mantel_haenszel_OR':str(mh),'mh_decimal':float(mh),'pooled_decimal':float(F(metrics(pooled)['odds_ratio']))}
if __name__=='__main__':print(json.dumps(calc(),indent=2))
